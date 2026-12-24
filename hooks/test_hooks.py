"""Install, prompt, search, trace and remove, in an empty home folder. Run: python hooks/test_hooks.py"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
RULES = "PROMPT UPGRADE"

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    home = Path(tmp)
    env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CONFIG_DIR", "QUICKVOCAB_HOME")}
    env.update(HOME=tmp, USERPROFILE=tmp, CODEX_HOME=str(home / ".codex"), PYTHONDONTWRITEBYTECODE="1")
    project = home / "demo"
    project.mkdir()
    (project / ".git").mkdir()

    def run(script, *args, payload=None):
        r = subprocess.run([sys.executable, str(HERE / script), *args], input=json.dumps(payload) if payload else "", env=env, cwd=project,
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, r.stderr
        return r.stdout

    def ask(prompt, tool=(), **extra):
        out = run("recall.py", "hook", *tool, payload={"prompt": prompt, **extra})
        return json.loads(out) if out else None

    def context(prompt, **extra):
        return ask(prompt, **extra)["hookSpecificOutput"]["additionalContext"]

    # Install: keeps other hooks and settings, adds itself once, leaves a broken file alone.
    for d in (".claude/projects/demo/memory", ".codex", ".cursor", ".gemini/config", "my notes"):
        (home / d).mkdir(parents=True)
    settings, other = home / ".claude/settings.json", {"hooks": [{"type": "command", "command": "echo hi"}]}
    settings.write_text(json.dumps({"model": "x", "hooks": {"UserPromptSubmit": [other]}}), encoding="utf-8")
    (home / ".codex/hooks.json").write_text("{broken", encoding="utf-8")
    run("install.py", "--notes", str(home / "my notes"), "--notes", str(home / ".claude/projects/demo/memory"))
    assert "skipped" in run("install.py")
    data = json.loads(settings.read_text(encoding="utf-8"))
    assert data["model"] == "x" and data["hooks"]["UserPromptSubmit"][0] == other and len(data["hooks"]["UserPromptSubmit"]) == 2
    assert (home / ".codex/hooks.json").read_text(encoding="utf-8") == "{broken"
    assert len(json.loads((home / ".cursor/hooks.json").read_text(encoding="utf-8"))["hooks"]["beforeSubmitPrompt"]) == 1

    # The installed command itself runs.
    command = data["hooks"]["UserPromptSubmit"][1]["hooks"][0]["command"]
    r = subprocess.run(command, shell=True, cwd=project, input='{"prompt": "fix it"}', env=env, capture_output=True, text=True, encoding="utf-8")
    assert RULES in r.stdout, r.stderr

    # Words: the right term, no game terms in other prompts, nothing for pasted text or commands.
    assert "CLS" in context("the layout jumps when the page loads")
    assert "RAG (ai)" in context("how does RAG use the notes")
    assert "(gaming)" not in context("make the page not jump around when it loads")
    assert "(gaming)" in context("in my game, how long do I get to pick up drops")
    assert "VOCABULARY" not in context('<pasted_content id="1">the layout jumps</pasted_content id="1"> why')
    assert ask("/clear") is None
    (home / ".quickvocab/words.json").write_text(json.dumps([{"term": "Goods-in", "aka": ["the dock"], "what": "Where boxes arrive."}]), encoding="utf-8")
    assert "Goods-in" in context("a box is still at the dock") and "Goods-in" not in context("fix the docker file")

    # Notes: found by words and by number, new files are picked up, secrets stay out of the trace.
    (home / ".claude/projects/demo/memory/printer.md").write_text("---\ndescription: Printer jams on thick labels\n---\nUse tray 2.", encoding="utf-8")
    (home / "my notes/Order.md").write_text("# Order\n\nOrder 1234567 was refunded.", encoding="utf-8")
    assert "printer.md" in context("why does the printer keep jamming on labels")
    assert "Order.md" in context("what happened with 1234567")
    assert "No record in this project of: 7654321" in run("recall.py", "search", "7654321")
    context("my password=hunter2hunter2 does not work on the printer")
    trace = run("recall.py", "trace")
    assert "printer.md" in trace and "CLS" in trace and "hunter2" not in next((home / ".quickvocab/projects").glob("*/trace.jsonl")).read_text(encoding="utf-8")

    # Other tools get their own format; Antigravity asks before every model call but is answered once per message.
    assert RULES in ask("fix it", ["cursor"])["additional_context"]
    assert RULES in ask("fix it", ["antigravity"])["injectSteps"][0]["systemMessage"]["systemMessage"]
    assert ask("fix it", ["antigravity"]) is None

    # A broken index or word list still sends the rules.
    (home / ".quickvocab/words.json").write_text("[broken", encoding="utf-8")
    assert "printer.md" in context("why does the printer keep jamming on labels")
    env["QUICKVOCAB_HOME"] = str(home / "bad")
    (home / "bad").mkdir()
    (home / "bad/projects").write_text("cannot create cache directories here", encoding="utf-8")
    assert RULES in context("fix it")
    del env["QUICKVOCAB_HOME"]

    # Remove: back to the original hooks.
    run("install.py", "--remove")
    assert json.loads(settings.read_text(encoding="utf-8")) == {"model": "x", "hooks": {"UserPromptSubmit": [other]}}

    # A real project, a second project, and a nested checkout with the same search terms.
    custom = home / "custom profile"
    custom.mkdir()
    env["CODEX_HOME"] = str(custom)
    cfg = custom / "hooks.json"
    foreign = {"type": "command", "command": "python /other/vendor/hooks/recall.py hook"}
    group = {"matcher": "my-trigger", "hooks": [foreign, {"type": "command", "command": "echo keep"}]}
    cfg.write_text(json.dumps({"model": "x", "hooks": {"UserPromptSubmit": [group]}}), encoding="utf-8")
    second, nested, viewer = home / "second", project / "nested", home / "viewer"
    for directory in (second, nested, viewer, project / "child"):
        directory.mkdir()
    (nested / ".git").mkdir()
    notes = home / "my notes"
    sub = notes / "deeper"
    sub.mkdir()
    order = sub / "correct.md"
    order.write_text("Paid in full.\n\nConfirmed 2345678\n\nDo not include this private body.", encoding="utf-8")
    for i in range(65):
        (notes / f"delayed{i}.md").write_text("delayed international order delivery tracking refund", encoding="utf-8")
    for i in range(200):
        (notes / f"unused{i}.md").write_text("other", encoding="utf-8")
    (second / "unrelated.md").write_text("Order 2345678", encoding="utf-8")
    (home / ".quickvocab/words.json").write_text("[]", encoding="utf-8")
    run("install.py", "--tool", "codex", "--project", str(project), "--area", "gaming",
        "--notes", str(notes), "--notes", str(sub), "--trace-dir", str(viewer))
    assert (home / ".codex/hooks.json").read_text(encoding="utf-8") == "{broken"
    assert json.loads(settings.read_text(encoding="utf-8"))["hooks"]["UserPromptSubmit"] == [other]
    installed = json.loads(cfg.read_text(encoding="utf-8"))
    entries = installed["hooks"]["UserPromptSubmit"]
    assert entries[0] == group and len(entries) == 2
    run("install.py", "--tool", "codex")
    assert json.loads(cfg.read_text(encoding="utf-8")) == installed
    query = "2345678 delayed international order delivery tracking refund"
    shown = context(query, cwd=str(project / "child"))
    assert "correct.md" in shown and "delayed0.md" not in shown and "Paid in full" not in shown
    assert "correct.md" in run("recall.py", "search", query).splitlines()[0]
    assert "correct.md" in run("recall.py", "trace")
    assert "correct.md" not in context(query, cwd=str(second))
    assert "correct.md" not in context(query, cwd=str(nested))
    assert "correct.md" not in context(query, workspace_roots=[str(second)])
    assert "correct.md" not in context(query, workspace_roots=[str(second), str(project)])
    assert "correct.md" in context(query, workspace_roots=[str(project)])
    assert "correct.md" not in run("recall.py", "trace", "--project", str(second))
    assert "correct.md" not in run("recall.py", "search", query, "--project", str(nested))
    assert "correct.md" not in context(query, cwd=str(home))
    assert "correct.md" in context(query, cwd=str(project))
    assert "unrelated.md" not in context(query, cwd=str(project))
    assert "Stun (gaming)" in context("stunned")
    assert "Stun (gaming)" not in context("we were stunned by the design", cwd=str(second))
    # Even Claude's memory is only indexed if specifically chosen.
    private_memory = home / ".claude/projects/private/memory"
    private_memory.mkdir(parents=True)
    (private_memory / "unrelated.md").write_text("2345678", encoding="utf-8")
    assert "unrelated.md" not in context(query)
    order.write_text("---\nsession: session-two\n---\n2345678", encoding="utf-8")
    for field in ("session_id", "conversation_id", "conversationId"):
        assert "correct.md" not in context(query, **{field: "session-two"})
    assert "correct.md" in context(query, session_id="session-one")
    assert "correct.md" in context(query, cwd=str(project))
    order.unlink()
    assert "correct.md" not in context(query)
    # No prompt content in spans, private deduplication state, or error reports.
    dummy = '{"password":"ExampleValue123", "api_key":"ExampleValue456"} amberZeppelin 773239481'
    assert ask(dummy, ["antigravity"], conversationId="sock")
    assert ask(dummy, ["antigravity"], conversationId="sock") is None
    assert ask(dummy, ["antigravity"], conversationId="shoe")
    context(dummy)
    assert len(list(viewer.glob("quickvocab-*.jsonl"))) >= 2
    for base in (home / ".quickvocab", viewer):
        for p in base.rglob("*"):
            if p.is_file() and (p.suffix in (".jsonl", ".log") or p.name.startswith("last-")):
                body = p.read_text(encoding="utf-8").lower()
                for marker in ("examplevalue", "amberzeppelin", "773239481", "paid in full", "session-two"):
                    assert marker not in body, (p, marker)
                if p.suffix == ".jsonl":
                    for line in body.splitlines():
                        span = json.loads(line)
                        assert span["kind"] in ("search", "recall") and span["dur_ms"] >= 0
                if os.name != "nt":
                    assert p.stat().st_mode & 0o077 == 0
    # Preserve a command beside ours in the same group, and retain the initial backup.
    entries[-1]["hooks"].append(foreign)
    cfg.write_text(json.dumps(installed), encoding="utf-8")
    run("install.py", "--tool", "codex", "--remove")
    assert json.loads(cfg.read_text(encoding="utf-8"))["hooks"]["UserPromptSubmit"] == [group, {"hooks": [foreign]}]
    backups = sorted(custom.glob("*.quickvocab-backup"))
    assert len(backups) == 2
    assert json.loads(backups[0].read_text(encoding="utf-8"))["hooks"]["UserPromptSubmit"] == [group]
    previous_span = {p: p.stat().st_size for p in viewer.glob("quickvocab-*.jsonl")}
    run("install.py", "--tool", "codex", "--project", str(project), "--clear-notes", "--clear-trace-dir")
    assert "printer.md" not in context("why does the printer keep jamming on labels")
    assert "printer.md" not in run("recall.py", "search", "why does the printer keep jamming on labels")
    assert {p: p.stat().st_size for p in viewer.glob("quickvocab-*.jsonl")} == previous_span

    # An unreadable settings path must not prevent setup of another requested client.
    settings.unlink()
    settings.mkdir()
    assert "skipped" in run("install.py", "--tool", "claude", "--tool", "codex")
    assert len(json.loads(cfg.read_text(encoding="utf-8"))["hooks"]["UserPromptSubmit"]) == 3
print("ok")
