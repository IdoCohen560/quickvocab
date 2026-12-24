# Changelog

## Unreleased

- Both desktop apps recognize IoU and NMS inside questions. Added 10 lookup checks covering box overlap, duplicate detections and a word containing the letters “iou”.
- Added 28 terms and 158 lookup questions for breakable scenery, NPC routes, combat timing, shop layouts, browser events, retries and computer vision. The glossary now has 2,728 terms and 10,542 aliases.
- Added 9 rendering and animation terms and 83 lookup checks for visibility tests, GPU waits, upscaling, moving light and limb placement. Both desktop apps recognize HZB and TSR inside questions. The glossary now has 2,700 terms and 10,025 aliases.

- Added 20 terms and 110 lookup checks for queued moves, shared pauses, docking, townspeople, map symbols, web controls, message delivery and machine learning. The glossary now has 2,691 terms and 9,918 aliases.
- Added 12 terms and 128 lookup questions about escorts, party controls, moving platforms, canceled touches, reward retries and evidence for AI answers.
- Added component visibility and 22 searches for missing character parts, limping, stun timers and controller feedback.

- Improved searches for short questions about game controls, web development, backend services and machine learning. Both platforms use the same tie-breaking rules.
- Expanded the offline glossary to 2,659 terms across 23 areas, with 9,509 aliases. Added guides for combat, audio, shop controls, design, frontend and backend development, AI and machine learning, and other everyday requests.
- Improved exact-name, phrase and plain-language matching on Windows and macOS. Added 2,977 example questions with expected results.
- Added plain-language questions about timed parries, held guards, temporary limps, navigating a town and keeping a party in view.
- Added 48 questions about gear upgrades, defensive odds, visible injuries and agents looking up notes.
- Added local JSON lookup for scripts and agents. The lookup command exits before launching the overlay.
- Improved recognition of longer technical names under the pointer on Mac.

## 1.0.1

Windows, run on a real Windows 11 PC for the first time:

- `windows\Install.cmd` adds Desktop and Start menu shortcuts.
- The window, switches, ask box, card and menu now match the Mac.
- Classic buttons and fields are named instead of showing as "Container".
- Closing the window no longer makes it impossible to reopen; starting the app again brings it back.

## 1.0.0

First release.

- Hover anything to see its name and an example request (macOS Accessibility, Windows UI Automation).
- Window with Live view, Pin on click and an ask box that takes words or plain-language questions.
- 99 backend and gaming words.
- Mac: optional on-device word reading for games, terminals and canvas drawings.
- Windows: not yet run on a real Windows screen; only its self-test runs in CI.
