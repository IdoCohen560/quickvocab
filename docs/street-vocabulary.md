# What changed when the wall broke?

Try this [set of lookup questions](../tests/street-queries.json) one symptom at a time. A punch lands, several bricks fly out, the player walks through the opening and a shopkeeper takes the long route. Each observation tells you something different.

## Did the blow connect?

- A **shape cast** sweeps a volume between two positions. Sweep the glove from its previous position to its current one. A single sample at the end can miss a thin wall. Compare [shape traces](https://dev.epicgames.com/documentation/unreal-engine/traces-in-unreal-engine---overview?lang=en-US), the **impact point** on the wall and the **time of impact**. In Unreal the [hit time](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Engine/FHitResult/Time?application_version=5.5) is a fraction along the sweep.
- An **animation event** can fire at a particular pose. [Animation notifies](https://dev.epicgames.com/documentation/unreal-engine/animation-notifies-in-unreal-engine?lang=en-US) can cue a swing sound even on a miss. Use a [collision result](https://dev.epicgames.com/documentation/unreal-engine/collision-in-unreal-engine---overview?lang=en-US) when the effect requires a hit.
- A **glancing blow** still connects. Check damage separately from the visual flinch. Some games [roll for a weaker hit](https://forum.lastepoch.com/t/beta-0-8-5d-patch-notes/48568) regardless of where the weapon landed. For **recovery**, time how soon the attacker can act. For **hitstun**, time the target.
- If the fight feels relentless, count the enemies attacking together and the gaps between attacks. **Attack slots** can limit simultaneous attackers. **Combat intensity** describes the current pressure. **Pacing** describes how that pressure rises and falls. See [Valve’s discussion of peaks and quiet periods](https://cdn.akamai.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf#page=78).

## Why does the grab button ignore an item?

A **context-sensitive action** lets one button do different things. A player might be able to pull a lever, catch an object or pick up armor. [Unreal’s interaction example](https://dev.epicgames.com/documentation/en-us/unreal-engine/lyra-sample-game-interaction-system-in-unreal-engine) shows how one target can offer several choices.

**Input priority** decides which valid action wins. [Enhanced Input](https://dev.epicgames.com/documentation/en-us/unreal-engine/enhanced-input-in-unreal-engine) lets a game prioritize control mappings. The **pickup prompt** should describe the result the player will get. Try the same dropped item twice, first with the stick centered and then while aiming. Repeat beside a lever. Check which target lights up and which item reaches the bag.

## Which parts should move?

**Destructible environment** describes the behavior a player sees. One way to implement it uses [Chaos destruction](https://dev.epicgames.com/documentation/unreal-engine/destruction-overview). A [Geometry Collection](https://dev.epicgames.com/documentation/en-us/unreal-engine/geometry-collections-user-guide) holds the pieces. [Mesh fracturing](https://dev.epicgames.com/documentation/en-us/unreal-engine/fracturing-geometry-collections-user-guide) determines their shapes. A [fracture cluster](https://dev.epicgames.com/documentation/unreal-engine/cluster-geometry-collections-user-guide-in-unreal-engine) can keep an arch together as the surrounding stones fall.

Watch the **debris** after the impact. A settled brick can remain visible and solid while its physics body sleeps. **Debris cleanup** can remove a fragment entirely. For example, Unreal’s [remove-on-sleep option](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/GeometryCollection?application_version=5.6) can retire a piece and dissolve its geometry after a threshold. Check which pieces must keep blocking movement.

## Who can use the shortcut?

| Observation | What to check |
| --- | --- |
| The player hits empty air at the doorway. | Inspect the **collision shape**. A visible hole can still have a solid collider across it. |
| The player gets through but the shopkeeper cannot. | Look for connected walkable areas on the **navigation mesh**. A [navigation mesh rebuild](https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-how-to-modify-the-navigation-mesh-in-unreal-engine) can update just the affected tiles. A **nav link** can connect separate areas that require a jump. |
| A parked cart blocks an otherwise clear route. | [NavMesh carving](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshObstacle.html) can take the cart’s footprint out of the walkable surface. [Local avoidance](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AboutObstacles.html) lets pedestrians steer around a moving cart. |
| New arrivals use the opening but walkers already on their way take the detour. | Look at **path replanning**. Compare the current path with a fresh request to the same destination. See when a navigation agent [updates its path](https://docs.godotengine.org/en/stable/classes/class_navigationagent3d.html#class-navigationagent3d-signal-path-changed). |

## Can I read the last item in the shop?

Keep the same type size and select the last row at a small window size. A tooltip covering it is **UI overlap**. A panel cutting off the bottom of its letters is **text clipping**. Try changing [tooltip placement](https://floating-ui.com/docs/flip) or allowing [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html). Put the list and [detail pane](https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail) in separate regions of a [layout grid](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_template_areas), with a row for the footer. Test [wider text spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) too.

On the web, [scroll padding](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-padding-bottom) can reserve space so a sticky footer leaves [keyboard focus visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html). Use [elementFromPoint](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint) to find the element under the pointer. A decorative layer with [pointer-events](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/pointer-events) set to `none` lets clicks reach an eligible element behind it.

Use [animationend](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event) for a completed CSS animation and [transitionend](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionend_event) for a completed property transition. Test cancellation and the case where the panel closes immediately without motion.

## What happens when an upgrade is bought?

In a **stat preview**, compare equipped gear with the proposed upgrade. Cancel once and check that the price and item are unchanged. Confirm once and check the receipt, balance and equipped stats.

A **dual write** can leave the payment in the database without a corresponding message. A [transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) stores the event with the update so a worker can publish it after commit. Consumers still need to tolerate duplicates. A [conditional request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Match) can reject a change to a stale version.

If clients keep retrying during an outage, check for a [retry storm](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/retry-storm/). [Retry jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) spreads attempts over time. Check the retry limit too.

## Can a model follow the pieces?

- [Instance segmentation](https://huggingface.co/docs/transformers/main/tasks/instance_segmentation) gives separate bricks their own masks. [Object tracking](https://docs.ultralytics.com/modes/track/) associates detections across frames. Watch for swapped IDs when pieces cross.
- [Intersection over union (IoU)](https://docs.pytorch.org/vision/stable/generated/torchvision.ops.box_iou.html) measures overlap. [Non-maximum suppression (NMS)](https://docs.pytorch.org/vision/stable/generated/torchvision.ops.nms.html) can use that measure to discard duplicate boxes. Check that two different bricks close together survive the filter.
- For a bot learning to use the opening, [action masking](https://gymnasium.farama.org/tutorials/training_agents/action_masking_taxi/) can exclude actions that are currently invalid. [Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf) can give feedback for progress. Verify that the bot reaches the exit instead of pacing near it for points.
