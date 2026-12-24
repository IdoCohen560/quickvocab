# Getting the party across the river

A player reports, “I rescued the scout, we got on the ferry, and then my reward appeared twice.” Try the [lookup questions](../tests/passage-queries.json) one observation at a time. The checks below use an example quest.

## From the rescue to the dock

| What the player sees | What to check |
| --- | --- |
| “Keep the scout safe until we get to the ferry.” | An **escort quest** has a destination and someone to protect. Try reaching the dock alone, then return with the scout. [Blizzard’s escort mission](https://news.blizzard.com/en-us/article/20241140/patch-3-6-preview-new-co-op-mission-mist-opportunities) uses moving targets that need protection. |
| “Hold the button until the gate opens.” | A **hold interaction** has a [hold duration](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Plugins/EnhancedInput/UInputTriggerHold). Release just before completion and check whether progress pauses or resets. Try a [single-press alternative](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107) for players who find holds difficult. |
| “Keep the beam going until something interrupts me.” | **Channeling** maintains an effect over time. Check release and stun separately. [Blizzard’s example](https://news.blizzard.com/en-gb/article/21866650/yrel-tips-from-zarmony-and-robadobah) shows how a stun can interrupt an ability. |
| “Turn the crank and pull the boat in.” | The **winch** takes up cable. Watch the distance between the boat and the dock as the line shortens. [Roblox’s rope constraint](https://create.roblox.com/docs/reference/engine/classes/RopeConstraint) gives the winch a target length and a speed. |
| “Wait until everybody is on the boat.” | **Boarding** gets a character aboard a vessel. Count passengers again if someone steps off. [Ubisoft’s boarding example](https://www.ubisoft.com/en-us/game/skull-and-bones/news-updates/1GVGIA7jDPyT3tnch9aYKo/devblog-strategizing-your-attack) requires ships to be close. **Game onboarding** teaches new players how to play. |

A **trigger volume** marks the area at the dock. An [overlap event](https://dev.epicgames.com/documentation/en-us/unreal-engine/events-in-unreal-engine) can show a prompt on entry and clear it on exit. An **overlap query** asks who is inside right now. Try loading a save with a character already inside the area.

## Who plays and who owns the key?

- **Hotseat multiplayer** passes control between turns on one device, as in [Quess](https://store.steampowered.com/app/3962760/). **Drop-in co-op** lets a friend join an active game, as in [Riverbond](https://news.xbox.com/en-us/2019/07/03/riverbond-brings-co-op-craziness-to-xbox-game-pass/). A disconnected player returning to their own character is a **rejoin**.
- **Party inventory** answers “Who has the key?” [Larian’s party search](https://docs.baldursgate3.game/index.php?title=GetItemByTagInPartyInventory) looks through individual bags. Check who can see or use the key in a **personal inventory**, who can withdraw it from a **shared stash**, and what happens to **shared loot** once someone takes it.
- A **story flag** can record that the scout is safe. [Quest flags in dialogue](https://docs.baldursgate3.game/index.php?title=Journal:_Using_Quest_Flags_in_Dialogue) let a later conversation reflect progress. To test persistence, finish the rescue, close the game and reopen the same save. Then check a fresh slot. [Epic’s tracker guide](https://dev.epicgames.com/documentation/fortnite/using-tracker-devices-in-fortnite-creative) distinguishes saving progress from sharing it among players.

## Motion and warnings

If a character drifts off the ferry while standing still, check how the [moving platform](https://docs.godotengine.org/en/stable/classes/class_characterbody3d.html) carries them. If the body rides correctly but a shoe skates along the deck, look for [foot sliding](https://dev.epicgames.com/documentation/en-us/unreal-engine/fix-foot-sliding-with-ik-retargeter-in-unreal-engine). Follow one plank through a few frames. **Foot locking** keeps a planted boot on that plank until lift-off. **Foot IK** adjusts the leg to meet the ramp. [Epic’s pose warping guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine) covers stride and slope adjustments.

**Easing** changes how the ferry starts or stops moving. On a web panel, the [CSS timing function](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function) controls how the transition speeds up and slows down.

An **attack telegraph** warns that a blow is coming. Record its first visible frame and the first frame the blow can land. An [animation event](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-notifies-in-unreal-engine) can trigger a warning sound at a particular pose. If two warnings play over each other, check [sound concurrency](https://dev.epicgames.com/documentation/unreal-engine/sound-concurrency-reference-guide?lang=en-US). Try the fight muted too. [Xbox’s sensory guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) explains how other cues can carry the same information.

## Following a reward from button to server

| Symptom | What to check |
| --- | --- |
| “I can only tell success from failure by the color.” | **Color independence** means a symbol or text also conveys the result. Try a grayscale view. Use a **status message** to announce success without moving focus. See W3C guidance on [use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color) and [status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html). |
| “I scrolled the page and the button stayed pressed.” | The browser can send a [pointercancel event](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointercancel_event). Clear the hold timer. [Pointer capture](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture) keeps later pointer events directed to one element during a drag. |
| “The coins appeared before the server answered.” | An [optimistic UI](https://react.dev/reference/react/useOptimistic) shows a likely result early. Force a rejected claim. An **optimistic rollback** should undo that pending change while preserving later credits. |
| “The claim timed out. I reconnected and got paid twice.” | Retrying one claim should be **idempotent**. Reuse its **idempotency key**. Test a second, legitimate claim with its own ID. [PlayFab’s inventory example](https://learn.microsoft.com/en-us/xbox/playfab/economy-monetization/economy-v2/tutorials/idempotent-transactions-and-retries) shows why the **idempotency window** matters when a retry comes much later. |

For a reward available once per player per quest, keep a durable receipt beyond the retry window. In a single database, a [unique constraint](https://www.postgresql.org/docs/current/ddl-constraints.html#DDL-CONSTRAINTS-UNIQUE-CONSTRAINTS) on the player and quest IDs can reject a second receipt. Record the receipt and balance change in a single [transaction](https://www.postgresql.org/docs/current/tutorial-transactions.html). Try submitting two claims at once and check the balance.

If a queue redelivers the award event, an [idempotent consumer](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html) can recognize the repeat. Check the scope of any [exactly-once delivery guarantee](https://cloud.google.com/pubsub/docs/exactly-once-delivery) separately. **Duplicate protection** in a loot table answers another question, whether the game should roll a collectible the player already owns.

## Finding and checking the evidence

Use [multimodal retrieval](https://learn.microsoft.com/en-us/azure/search/multimodal-search-overview) to find a screenshot from a description or matching notes from an image. [Hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) combines search methods such as keywords and vectors, even for text alone. An **agent trace** can show which results came back.

**Grounding** means tying the answer to that evidence. **Groundedness** measures how well the evidence supports the answer. [Google’s grounding guide](https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding?hl=en) shows how to check individual claims. A screenshot of two reward notices supports “the notice appeared twice.” To conclude that the player was paid twice, check the recorded balance changes.
