<p align="center"><img src="docs/banner.svg" alt="QuickVocab: point at anything to learn what it is called" width="100%"></p>

<p align="center">
  <a href="https://github.com/IdoCohen560/quickvocab/releases/latest"><img src="https://img.shields.io/github/v/release/IdoCohen560/quickvocab?color=ff9429&style=for-the-badge&label=download" alt="Download the latest release"></a>
</p>

<p align="center">
  <a href="https://github.com/IdoCohen560/quickvocab/actions/workflows/check.yml"><img src="https://github.com/IdoCohen560/quickvocab/actions/workflows/check.yml/badge.svg" alt="Checks"></a>
  <img src="https://img.shields.io/badge/macOS-14%2B-black?logo=apple" alt="macOS 14+">
  <img src="https://img.shields.io/badge/Windows-11-0078d4" alt="Windows 11">
  <img src="https://img.shields.io/badge/network-none-2ea44f" alt="No network">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT"></a>
</p>

<p align="center"><b>You can see the thing you want to change, but not name it.</b><br>
Point at it. QuickVocab says what it is called and gives you a sentence to say to an agent about it.</p>

<p align="center"><img src="docs/windows.png" alt="The QuickVocab window: Live view and Pin on click switches, and results for the question 'enemy wants to attack me'" width="480"><br>
<sub>The window on Windows 11. The Mac window has the same layout.</sub></p>

## ⬇️ Install

<table>
<tr><th width="50%">🪟 Windows 11</th><th width="50%">🍎 Mac (macOS 14+)</th></tr>
<tr valign="top"><td>

1. Download `QuickVocab-…-windows.zip` from the [latest release](https://github.com/IdoCohen560/quickvocab/releases/latest)
2. Right-click → **Extract All**, into a folder you will keep
3. Double-click **`windows\Install.cmd`**

That adds **QuickVocab** to your Desktop and Start menu and opens it. No admin rights, nothing else to install.
If Windows SmartScreen appears, choose **More info → Run anyway**.

</td><td>

1. Download `QuickVocab-…-mac.zip` from the [latest release](https://github.com/IdoCohen560/quickvocab/releases/latest)
2. Unzip and move **QuickVocab** to Applications
3. Open it. It is not notarized, so the first time go to **System Settings → Privacy & Security → Open Anyway**
4. Allow **Accessibility** when asked

</td></tr>
</table>

## 🎯 Use

| You want to | Do this | Mac | Windows |
|---|---|---|---|
| **Name something** | Point at it | | |
| **Ask** | Type a word (*middleware*) or describe it (*enemy wants to attack me*) | `⌃⌥L` | `Ctrl+Alt+L` |
| **Pin a name** | **Pin on click**: the click names the thing instead of pressing it, and copies the request. `Esc` stops | `⌃⌥I` | `Ctrl+Alt+I` |
| **Pause** | **Live view** switch | `⌃⌥V` | `Ctrl+Alt+V` |
| **Quit** | | `⌃⌥Q` | `Ctrl+Alt+Q` |

Closing the window keeps QuickVocab running. Open it again from the Dock or **Aa** menu on Mac, or the shortcut or tray icon on Windows.

## 📚 What it knows

- **Interface parts:** buttons, toggles, sheets, breadcrumbs, toasts and more, in [`glossary/terms.json`](glossary/terms.json)
- **2,728 technical terms** across 23 areas in [the glossary](glossary/concepts.json), including 1,195 game terms, 123 frontend terms, 134 backend terms and 178 AI and machine learning terms. These counts refer to this source tree. Check the changelog for the contents of a downloaded release.

Describe what happened in your own words. When several results match a single word, QuickVocab prefers a matching term or alias over a passing mention in an example.

| What you type | What to look for |
| --- | --- |
| I pressed jump right before landing | Jump buffering |
| The sword should sound like it hits metal | Impact sound |
| I need more monsters at once | Enemy cap |
| How long do I get to pick up drops? | Loot window |
| What can I sell the organs for? | Resale value |
| Record the whole run in one take without skipping anything | Uncut footage |
| Where can I compare the playable characters? | Playable roster |
| Can I turn the character around and see the stitching? | Model viewer |
| Why does it cost more here? | Price breakdown |
| The text goes outside of the button | Overflow |
| My wallet says 1 coins | Pluralization |
| Two things waiting on each other | Deadlock |
| His feet skate across the deck when the ferry moves | Foot sliding |
| The shopkeepers stand still like mannequins in town | Idle animation |
| The server received the same move twice | Message deduplication |
| How long does the server remember a retry key? | Idempotency window |

Browse the examples and sources for [games](docs/game-vocabulary.md), [characters and shops](docs/character-vocabulary.md), [playtests and recordings](docs/playtest-vocabulary.md), [interfaces and design](docs/interface-vocabulary.md), [software](docs/software-vocabulary.md) and [questions across all 23 areas](docs/breadth-vocabulary.md). See also [motion and combat audio](docs/sound-vocabulary.md), [graft feedback and shop controls](docs/hud-vocabulary.md), [frontend, backend and machine learning](docs/stack-vocabulary.md), [service terminology](docs/precision-vocabulary.md), [the studio guide](docs/studio-vocabulary.md), [commonly confused terms](docs/distinctions-vocabulary.md), [everyday wording](docs/coverage-vocabulary.md), [gear upgrades and agent recall](docs/upgrade-vocabulary.md) and [audio, shop labels and model timing](docs/voice-vocabulary.md).

Follow a [rescue from the ferry to the reward receipt](docs/passage-vocabulary.md) for examples of party controls, animation, web feedback, retries and checking AI answers against evidence.
Learn to [read a frame profile](docs/render-vocabulary.md) to tell a visibility test from a GPU wait and see how games reconstruct detail in motion.
Follow a [broken wall and a crowded shop menu](docs/street-vocabulary.md) to distinguish collision, navigation, tooltip placement, retry storms and tracking individual objects.
Explore [queued rolls, steering and a busy harbor](docs/helm-vocabulary.md) for controller input, multiplayer pauses, shop icons and training a bot from demonstrations.

If a result misses the point, add the phrasing to the matching concept and add a question under [tests](tests). See the [agent guide](skills/quickvocab/SKILL.md) for local text lookup.

## 🔒 Privacy

- No network calls, and nothing is saved.
- Interface parts are read from the operating system's accessibility tree, not from pictures of your screen.
- **Optional, Mac only:** games, terminals and canvas drawings have no accessibility tree. If you choose **Read words in games and terminals** and allow Screen Recording, it captures a small area around your pointer, reads the words on your Mac with Apple's Vision, and discards it.

## ⚠️ Limits

- It names what apps expose. Web words such as *toast* or *card* depend on the page's class names.
- Word reading in games is Mac only, and reads words, not pictures.
- On Windows, a second monitor with different scaling can offset the orange outline.

<details>
<summary><b>🛠 Develop</b></summary>

| | |
|---|---|
| Get the source | `git clone https://github.com/IdoCohen560/quickvocab` |
| Mac: build, self-test, install | `./build.sh` |
| Mac: word recognition test | `build/QuickVocab.app/Contents/MacOS/QuickVocab --ocr-test` |
| Windows: self-test | `powershell -ExecutionPolicy Bypass -File windows\quickvocab.ps1 -SelfTest` |
| Release zips | `./package.sh 1.0.1` |
| Agent skill | `npx skills add IdoCohen560/quickvocab --skill quickvocab` |

[`AGENTS.md`](AGENTS.md) routes to each part.

</details>

<p align="center"><sub><a href="CHANGELOG.md">Changelog</a> · <a href="https://github.com/IdoCohen560/quickvocab/issues">Report a problem</a> · Started from <a href="https://github.com/olafBobryk/skills">olafBobryk's vocabulary-board</a> idea · The banner is an illustration</sub></p>
