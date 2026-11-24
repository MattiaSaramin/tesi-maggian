"""Sensori del harness di Claude Code per la tesi sulle lotterie degli scontrini.

Adattato da ``abm-thesis/.claude/hooks/sensori.py``. Due modi, chiamati dagli
hook in ``.claude/settings.json``:

``stop``
    Hook Stop. Se il diff di ``sections/``, ``preamble.tex``, ``main.tex``,
    ``code/`` o ``data/`` rispetto a HEAD (file nuovi compresi) è cambiato
    dall'ultimo passaggio verde, lancia ``scripts/check_thesis.py``. Rosso:
    exit 2, Claude non chiude il turno e riceve l'output. Dopo 3 blocchi
    consecutivi sullo stesso diff lascia chiudere e avvisa Mattia.

``pre-bash``
    Hook PreToolUse su Bash e PowerShell. Comandi non git: passa subito.
    ``git ... push``: chiede conferma (METHODOLOGY §3).
    ``git commit`` con trailer ``Co-Authored-By``: negato (METHODOLOGY §3).
    ``git commit`` con controlli bloccanti rossi sul diff corrente: negato.

Stato in ``.claude/sensori_state.json`` (ignorato da git).
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WATCHED = ["sections", "preamble.tex", "main.tex", "code", "data"]
CHECK_TIMEOUT = 170  # l'hook ha 180 s in settings.json
MAX_STOP_BLOCKS = 3
TAIL_LINES = 40


def project_dir(payload):
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or ".").resolve()


def git(root, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    out = subprocess.run(["git", "--no-optional-locks", *args], cwd=root, env=env,
                         capture_output=True)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.decode(errors="replace").strip())
    return out.stdout


def fingerprint(root):
    """Hash del diff dei percorsi sorvegliati rispetto a HEAD, file nuovi compresi.
    Stringa vuota se non c'è nessuna modifica."""
    diff = git(root, "diff", "HEAD", "--binary", "--", *WATCHED)
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z", "--", *WATCHED)
    names = sorted(n for n in untracked.decode().split("\0") if n and "__pycache__" not in n)
    if not diff and not names:
        return ""
    h = hashlib.sha256(diff)
    for name in names:
        h.update(name.encode())
        try:
            h.update((root / name).read_bytes())
        except OSError:
            pass
    return h.hexdigest()


def load_state(root):
    try:
        return json.loads((root / ".claude" / "sensori_state.json").read_text())
    except (OSError, ValueError):
        return {}


def save_state(root, state):
    path = root / ".claude" / "sensori_state.json"
    try:
        path.write_text(json.dumps(state, indent=1))
    except OSError:
        pass


def run_checks(root):
    """(ok, testo). ok è None se i controlli non si possono eseguire."""
    script = root / "scripts" / "check_thesis.py"
    if not script.exists():
        return None, f"sensori non eseguiti: manca {script}"
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    try:
        out = subprocess.run([sys.executable, str(script)], cwd=root, env=env,
                             capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=CHECK_TIMEOUT)
    except subprocess.TimeoutExpired:
        return False, f"check_thesis.py oltre {CHECK_TIMEOUT} s"
    text = (out.stdout + out.stderr).strip().splitlines()
    tail = "\n".join(text[-TAIL_LINES:])
    return out.returncode == 0, tail


def check(root, state, fp):
    """Lancia i controlli se ``fp`` non è già verde. Aggiorna lo stato."""
    if not fp or state.get("green") == fp:
        return True, ""
    ok, text = run_checks(root)
    if ok:
        state.update(green=fp, blocks=0, red=None)
    save_state(root, state)
    return ok, text


def mode_stop(root, payload):
    state = load_state(root)
    fp = fingerprint(root)
    ok, text = check(root, state, fp)
    if ok:
        return 0
    if ok is None:
        print(text, file=sys.stderr)
        return 1
    blocks = state.get("blocks", 0) + 1 if state.get("red") == fp else 1
    state.update(red=fp, blocks=blocks)
    save_state(root, state)
    if blocks > MAX_STOP_BLOCKS:
        print(json.dumps({"systemMessage":
              f"Sensori: controlli bloccanti ancora rossi dopo {MAX_STOP_BLOCKS} tentativi; "
              "il turno si chiude con il rosso. Controlla prima di committare."}))
        return 0
    print("Sensori rossi: scripts/check_thesis.py fallisce sul diff corrente "
          f"(tentativo {blocks} di {MAX_STOP_BLOCKS}).\n"
          "Correggi prima di chiudere. Se il rosso è atteso (es. una chiave che Mattia "
          "deve ancora aggiungere in Zotero), non aggirare il controllo: dillo a Mattia "
          "e lascia il diff com'è.\n\n" + text,
          file=sys.stderr)
    return 2


GIT_CMD = re.compile(r"(?:^|[;&|(\s])git(?:\.exe)?(?:\s|$)")
PUSH = re.compile(r"\bgit\b[^;&|\n]*\bpush\b")
COMMIT = re.compile(r"\bgit\b[^;&|\n]*\bcommit\b")
TRAILER = re.compile(r"co-authored-by", re.I)


def decision(kind, reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": kind,
        "permissionDecisionReason": reason}}))
    return 0


def mode_pre_bash(root, payload):
    cmd = (payload.get("tool_input") or {}).get("command") or ""
    if not GIT_CMD.search(cmd):
        return 0
    if PUSH.search(cmd):
        return decision("ask", "METHODOLOGY §3: nessun push senza conferma esplicita di Mattia.")
    if not COMMIT.search(cmd):
        return 0
    if TRAILER.search(cmd):
        return decision("deny", "METHODOLOGY §3: niente trailer Co-Authored-By nei commit. "
                                "Rifai il commit senza.")
    state = load_state(root)
    ok, text = check(root, state, fingerprint(root))
    if ok is False:
        return decision("deny", "Controlli bloccanti rossi sul diff corrente: niente commit.\n\n" + text)
    return 0


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        payload = {}
    root = project_dir(payload)
    try:
        if mode == "stop":
            return mode_stop(root, payload)
        if mode == "pre-bash":
            return mode_pre_bash(root, payload)
    except RuntimeError as e:  # git non disponibile o repository non valida
        print(f"sensori: {e}", file=sys.stderr)
        return 1
    print(f"sensori: modo sconosciuto {mode!r}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
