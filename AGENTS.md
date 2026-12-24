# quickvocab: hover anything on macOS or Windows, see what it is called

| Task | Go to |
|------|-------|
| Add or fix a word | `glossary/terms.json` (UI; keys: `role:`, `subrole:`, `class:`), or `glossary/concepts.json` (any area), then `./build.sh` |
| Change how the app behaves | `app/CONTEXT.md` |
| Windows version | `windows/CONTEXT.md` |
| Change the prompt hook or note search | `hooks/recall.py` (rules text: `hooks/prompt-upgrade.md`), then `python hooks/test_hooks.py` |
| Make a vocabulary board or use the live app as an agent | `skills/quickvocab/SKILL.md` |
