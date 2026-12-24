"""Local settings and cache boundaries shared by the installer and the prompt hook."""
import hashlib
import json
import os
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = Path(os.environ.get("QUICKVOCAB_HOME") or Path.home() / ".quickvocab").expanduser().resolve()
CONFIG = HOME / "config.json"
CLAUDE = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
CODEX = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")


def settings(path):
    obj = json.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else {}
    if not isinstance(obj, dict):
        raise ValueError("expected a JSON object")
    return obj


def save(path, obj):
    """Never leave a truncated settings file after an interrupted write."""
    if path.is_symlink():
        raise ValueError("configure the real file rather than a settings symlink")
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    output = tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False)
    tmp = Path(output.name)
    try:
        with output:
            json.dump(obj, output, indent=2, ensure_ascii=False)
            output.write("\n")
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def area(root):
    return hashlib.sha256(os.fsencode(os.path.normcase(str(root)))).hexdigest()[:24]


def project(cwd=None):
    """Use the closest configured ancestor, stopping at a nested repository."""
    here = Path(cwd or Path.cwd()).resolve()
    configured = settings(CONFIG).get("projects", {})
    if not isinstance(configured, dict):
        raise ValueError("projects must be a JSON object")
    roots = {Path(p): v for p, v in configured.items()}
    for parent in (here, *here.parents):
        if parent in roots:
            if not isinstance(roots[parent], dict):
                raise ValueError("invalid project configuration")
            return parent, roots[parent]
        if (parent / ".git").exists():
            return parent, {}
        if parent == Path.home():
            break
    return here, {}


def cache(root):
    result = HOME / "projects" / area(root)
    for p in (HOME, result.parent, result):
        p.mkdir(parents=True, exist_ok=True, mode=0o700)
    return result
