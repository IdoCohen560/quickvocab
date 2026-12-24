#!/usr/bin/env python3
"""Connect QuickVocab to a local client. Notes are opt-in and scoped to one project.

  install.py --tool codex
  install.py --project PATH --notes FOLDER --notes FILE.md
  install.py --project PATH --clear-notes
  install.py --remove             disconnect, keep the local index
"""
import argparse
import json
import os
import re
import shlex
import shutil
import sys
import time
from pathlib import Path

from workspace import CLAUDE, CODEX, CONFIG, HERE, project, save, settings

SCRIPT = (HERE / "recall.py").as_posix()
TOOLS = {"claude": CLAUDE / "settings.json", "codex": CODEX / "hooks.json",
         "cursor": Path.home() / ".cursor/hooks.json", "antigravity": Path.home() / ".gemini/config/hooks.json"}


def command(tool):
    exe = Path(sys.executable).as_posix()
    if os.name == "nt":
        # Client shells vary. Use the same interpreter, never an ambiguous quoted program in PowerShell.
        if any(re.search(r'[%!$"^\x60\r\n]', p) for p in (exe, SCRIPT)):
            raise ValueError("use an installation path without shell substitutions")
        if not re.fullmatch(r"[\w./:-]+", exe):
            if tool == "cursor":
                exe = '& "' + exe + '"'
            elif shutil.which("python.exe") and Path(shutil.which("python.exe")).samefile(sys.executable):
                exe = "python.exe"
            else:
                raise ValueError("put this Python interpreter on PATH or install it in a path without spaces")
        script = '"' + SCRIPT + '"'
    else:
        exe, script = shlex.quote(exe), shlex.quote(SCRIPT)
    return f"{exe} -B {script} hook {tool} --quickvocab"


def ours(entry):
    cmd = entry.get("command", "") if isinstance(entry, dict) else ""
    return isinstance(cmd, str) and bool(re.search(
        r"/hooks/recall\.py[\"']? hook (?:claude|codex|cursor|antigravity) --quickvocab$", cmd))


def without_ours(entries, grouped):
    if not isinstance(entries, list):
        raise ValueError("hook entries must be a list")
    output = []
    for entry in entries:
        if grouped and isinstance(entry, dict) and isinstance(entry.get("hooks"), list):
            keep = [h for h in entry["hooks"] if not ours(h)]
            if keep or not entry["hooks"]:
                output.append({**entry, "hooks": keep})
        elif not ours(entry):
            output.append(entry)
    return output


def connect(tool, path, remove):
    data = settings(path)
    before = json.dumps(data)
    anti = tool == "antigravity"
    group = "quickvocab" if anti else "hooks"
    event = "PreInvocation" if anti else "beforeSubmitPrompt" if tool == "cursor" else "UserPromptSubmit"
    node = data.get(group, {})
    if not isinstance(node, dict):
        raise ValueError("expected an object for " + group)
    grouped = tool in ("claude", "codex")
    old = node.get(event, [])
    entries = without_ours(old, grouped)
    if not remove:
        hook = {"command": command(tool), "timeout": 10}
        if tool != "cursor":
            hook["type"] = "command"
        else:
            data.setdefault("version", 1)
        entries.append({"hooks": [hook]} if grouped else hook)
    if entries:
        data.setdefault(group, {})[event] = entries
    elif old:
        del node[event]
        if anti and not node:
            del data[group]
    if json.dumps(data) != before:
        if path.exists():
            backup = path.with_name(f"{path.name}.{time.time_ns()}.quickvocab-backup")
            with path.open("rb") as source, backup.open("xb") as dest:
                shutil.copyfileobj(source, dest)
        save(path, data)
    print(f"{tool}: {'disconnected' if remove else 'connected'} ({path})")


def configure(args):
    root = Path(args.project).expanduser().resolve() if args.project else project()[0]
    if not root.is_dir():
        raise ValueError(f"Not a project directory: {root}")
    cfg = settings(CONFIG)
    projects = cfg.setdefault("projects", {})
    if not isinstance(projects, dict):
        raise ValueError("projects must be an object")
    entry = projects.setdefault(str(root), {})
    if not isinstance(entry, dict):
        raise ValueError("project settings must be an object")
    if args.clear_notes:
        entry.pop("notes", None)
    for name in args.notes:
        path = Path(name).expanduser().resolve()
        if not path.is_dir() and not (path.is_file() and path.suffix.lower() == ".md"):
            raise ValueError(f"Not a notes directory or Markdown file: {path}")
        if str(path) not in entry.setdefault("notes", []):
            entry["notes"].append(str(path))
    if args.area:
        entry["area"] = args.area
    if args.clear_trace_dir:
        entry.pop("trace_dir", None)
    if args.trace_dir:
        directory = Path(args.trace_dir).expanduser().resolve()
        if not directory.is_dir():
            raise ValueError(f"Not a trace directory: {directory}")
        entry["trace_dir"] = str(directory)
    save(CONFIG, cfg)
    print(f"Project {root} has {len(entry.get('notes', []))} note sources.")


def main():
    if os.name != "nt":
        os.umask(0o077)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", metavar="PATH", help="limit notes to this project or its subfolders")
    ap.add_argument("--area", choices=("gaming", "auto"), help="allow game terms for short prompts in a game project")
    ap.add_argument("--notes", action="append", default=[], metavar="PATH")
    ap.add_argument("--clear-notes", action="store_true")
    ap.add_argument("--clear-trace-dir", action="store_true")
    ap.add_argument("--trace-dir", metavar="DIR", help="also record redacted project spans in an existing local viewer directory")
    ap.add_argument("--tool", action="append", choices=TOOLS, help="only configure this client, repeatable")
    ap.add_argument("--remove", action="store_true")
    args = ap.parse_args()
    if args.notes or args.clear_notes or args.area or args.trace_dir or args.clear_trace_dir:
        try:
            configure(args)
        except (OSError, ValueError, TypeError) as e:
            ap.error(str(e))
    count = 0
    for tool in dict.fromkeys(args.tool or TOOLS):
        path = TOOLS[tool]
        if not path.parent.is_dir():
            if args.tool:
                print(f"{tool}: skipped, no profile at {path.parent}")
            continue
        try:
            connect(tool, path, args.remove)
            count += 1
        except (OSError, ValueError) as e:
            print(f"{tool}: skipped, cannot update {path} ({e})")
    if not count:
        sys.exit("No supported client could be configured.")
    if not args.remove:
        print("Restart your clients. In Codex review the command in /hooks.")


if __name__ == "__main__":
    main()
