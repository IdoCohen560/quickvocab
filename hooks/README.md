# QuickVocab prompt hook

The client sends your request to a local Python process. It looks for relevant terms and optional project references, then asks the agent to restate the intended task in plain language. The original user message stays intact. The agent decides how to respond.

## Connect one client

Use Python 3.10 or newer with SQLite FTS5. A virtual environment works if you keep its interpreter at the same path. On Windows, replace `python3` with `py -3`.

```sh
python3 hooks/install.py --tool codex
```

Repeat `--tool` to select more clients. Without it, the installer targets all four supported profile directories that exist. The installer preserves unrelated hooks and saves a separate, dated backup before changing an existing settings file. It skips settings it cannot parse or open. Read the reported paths and restart your client.

| Client | Profile and event | Check |
|---|---|---|
| [Codex](https://developers.openai.com/codex/hooks/) | `$CODEX_HOME/hooks.json`, normally `~/.codex/hooks.json`, on `UserPromptSubmit` | Open `/hooks`, inspect the command and trust it if correct. Changed commands require review again. |
| [Claude Code](https://code.claude.com/docs/en/hooks) | `$CLAUDE_CONFIG_DIR/settings.json`, normally `~/.claude/settings.json`, on `UserPromptSubmit` | Inspect the registered command in `/hooks`. |
| Cursor | `~/.cursor/hooks.json` on `beforeSubmitPrompt` | Delivery of added context depends on client support. |
| Antigravity | `~/.gemini/config/hooks.json` on `PreInvocation` | Subsequent calls for the same input in a conversation skip duplicate lookups. |

The automated tests check the JSON payloads for each client. Run a real prompt in your client and inspect the local trace to confirm execution. An entry proves a lookup occurred. It cannot prove that a model used a suggestion.

## Choose a project

The hook searches no notes until you choose a file or directory. Add a specific memory directory the same way as any other Markdown source. Review its contents first. Keep private and unrelated files outside the chosen folders.

```sh
python3 hooks/install.py --tool codex --project "/work/app" --notes "/work/app/docs" --notes "/work/app/DECISIONS.md"
python3 hooks/recall.py search "loading indicator" --project "/work/app"
python3 hooks/recall.py trace 5 --project "/work/app"
```

Inside the project you can omit `--project`. The nearest configured ancestor wins. A nested Git checkout starts a separate scope. Related checkouts and WSL and Windows profiles need their own configuration. Use `--area gaming` for projects where brief requests often refer to game mechanics. `--area auto` restores automatic selection. Use `--clear-notes` with the project and client to detach its sources.

The hook indexes ordinary Markdown files up to 4 MiB. It skips symbolic links, hidden subdirectories, nested Git projects, vendor and node_modules directories. A short command or a weak match may yield no references. An exact ticket or order number takes priority over word matches. The agent receives source references and can inspect the original notes. The manual search command prints matching excerpts locally.

## Local data

The default data directory is `~/.quickvocab`. Set `QUICKVOCAB_HOME` consistently in the installer and client to move it.

| Path | Contents |
|---|---|
| `config.json` | Explicitly chosen project paths, note sources, areas and optional trace folders |
| `projects/<key>/recall.db` | Searchable local copies of selected Markdown, metadata and the glossary |
| `projects/<key>/trace.jsonl` | Lookup time, duration, public vocabulary, identifier counts, matching filenames and scores |
| `projects/<key>/last-*.json` | An Antigravity duplicate-detection digest per conversation |
| `words.json` | Optional personal vocabulary in the [glossary format](../glossary/concepts.json), shared across this profile |
| `rules.md` | Optional replacement for [the rewrite instructions](prompt-upgrade.md) |
| `errors.log` | Diagnostic categories and exception types |

The hook itself makes no network requests. It omits raw prompts, query words, note bodies, private vocabulary and original session IDs from traces. Filenames and public term names can reveal the topic. The AI service can see references, matching definitions and any files the agent subsequently opens. Other tools may have their own logging policies.

For an existing local JSONL viewer, add `--trace-dir "/path/to/existing/directory"` for that project. The hook writes its own `quickvocab-*.jsonl` files with timing, opaque session and span IDs and redacted recall or search results. It leaves existing client traces alone. Use `--clear-trace-dir` to stop writing additional copies.

## Disconnect or update

Run `python3 hooks/install.py --tool codex --remove` to disconnect that client. Other integrations and cached data are kept. After disconnecting and closing the client you can remove the project's cache, any copied traces and any settings backups you no longer need. To change the path of this checkout, rerun the installer from the new location and review the updated command.

Run `python3 hooks/test_hooks.py` in a checkout to test installation, retrieval, isolation and removal in a temporary profile.
