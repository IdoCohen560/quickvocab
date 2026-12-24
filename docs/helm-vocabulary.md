# From a queued roll to a busy harbor

A guest presses roll while recovering from a hit. The stick springs back before the character can move. When the host switches windows, the enemies keep attacking. Split this report into the [lookup questions](../tests/helm-queries.json) below. Some descriptions point to two distinct things worth checking.

## Which input counted?

| What the player says | What to investigate |
| --- | --- |
| “Roll now. I already pressed B.” | A **dodge roll** is the move. The **input buffer** holds a request until the move becomes legal or the request expires. Check **input consumption** by tapping once and watching for two rolls. [Photon’s network input guide](https://doc.photonengine.com/fusion/v2/manual/input/player-input) distinguishes button state from a new press. |
| “I pushed left, but the stick came back before I rolled.” | An **input snapshot** captures direction at a specific moment. Compare the [controller reading](https://learn.microsoft.com/en-us/xbox/gdk/docs/reference/input/gameinput/interfaces/igameinputreading/igameinputreading) at the press with the reading when the move starts. Try returning to **stick center**, then reversing direction. A [deadzone](https://learn.microsoft.com/en-us/windows/uwp/gaming/gamepad-and-vibration) can absorb small deviations at rest. |
| “The host switched windows. Everyone should pause.” | [Losing focus](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/MonoBehaviour.OnApplicationFocus.html) can trigger **auto-pause**. For a **multiplayer pause**, check [who can pause the session](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/AGameModeBase/SetPause). Compare enemy positions and timers on both screens before resuming. |

**Simulation determinism** means the same starting state, rules and input sequence produce the same state changes. A **deterministic replay** lets you check that property with recorded inputs. Save the [random generator state](https://doc.photonengine.com/quantum/v3/manual/rngsession) and compare [checksums during playback](https://doc.photonengine.com/quantum/v3/manual/testing). For a different question, “What are my odds with the shield up?”, vary the seeds and count successful blocks among eligible hits. **Block chance**, damage stopped and the chance of a **self-stun** each need a separate measurement.

## Approaching the harbor

A **boat wake** can reveal a curved path while the hull points straight ahead. [Epic’s water system](https://dev.epicgames.com/documentation/en-us/unreal-engine/water-system-in-unreal-engine) includes wakes. To test steering by the foam, compare the visible trail with the vessel’s **position history**. A [trail’s points](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/TrailRenderer.GetPositions.html) can fade before the game discards its [record of earlier positions](https://doc.photonengine.com/fusion/v2/manual/advanced/lag-compensation).

For **stern-first docking**, the vessel’s rear approaches the berth first. The [Royal Yachting Association’s illustration](https://www.rya.org.uk/boating-abroad/med-mooring-stern-to/) shows the orientation. Test a backward approach, a bow-first approach and a turn in place. Only the first should pass a challenge that requires backing into the berth.

## What makes the town feel inhabited?

- “The street is empty” points to **crowd density**. Try [different crowd levels](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration?lang=en-US) near the gate, the square and a quiet lane.
- “People should walk to work” suggests an **NPC schedule**. [Trips for work and leisure](https://www.paradoxinteractive.com/games/cities-skylines-ii/features/traffic-ai) give characters destinations. Load a save at noon and check where the baker should be. If the baker is already there but stands like a statue, look at [idle animation](https://dev.epicgames.com/documentation/unreal-engine/animation-in-lyra-sample-game-in-unreal-engine).
- “Which shop is which?” calls for a distinct **map icon** for each service. Try [an icon on the minimap](https://dev.epicgames.com/documentation/en-us/fortnite/using-map-indicator-devices-in-fortnite-creative) at the smallest size. A [map legend](https://doc.arcgis.com/en/dashboards/latest/get-started/map-legend.htm) explains what the symbols mean.

## Similar symptoms in software

A browser game can read a controller through the [Gamepad API](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API). For a keyboard shortcut firing repeatedly, inspect [KeyboardEvent.repeat](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat). For a stuck key after switching windows, try clearing held state on [window blur](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur_event). Use [page visibility](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API) to check whether the page is hidden. An unfocused window can still be visible.

With duplicate commands, test [message deduplication](https://learn.microsoft.com/en-us/azure/service-bus-messaging/duplicate-detection) using the same message ID, then send a deliberate second move with a fresh ID. For position updates arriving out of order, a [sequence number](https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-sequencing) identifies which sample is newer within one stream. Check [publisher confirms and consumer acknowledgments](https://www.rabbitmq.com/docs/confirms) separately to find out which handoff succeeded.

## Teaching a bot to dock

[Imitation learning](https://unity-technologies.github.io/ml-agents/ML-Agents-Overview/) lets a bot learn from demonstrations. **Behavioral cloning** uses examples paired with target actions. Match each view of the berth to the player’s steering input, then test the bot at an unfamiliar dock.

If training the bot twice produces different results, check [training reproducibility](https://docs.pytorch.org/docs/stable/notes/randomness.html), including the data order, software and hardware. If a trained language model gives different answers to the same prompt, check [token sampling](https://huggingface.co/docs/transformers/generation_strategies). If a model predicts an 80% chance of docking successfully, check [probability calibration](https://scikit-learn.org/stable/modules/calibration.html) by comparing that prediction with the success rate across many similar forecasts.
