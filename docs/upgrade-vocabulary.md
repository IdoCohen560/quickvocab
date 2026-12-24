# What changed when I upgraded my shield?

Try the [lookup questions](../tests/upgrade-queries.json) one change at a time. “My shield got better” could mean it blocks more hits, stops more damage per block or protects its wearer from a stun.

| What the player means | Term to try | What to check |
| --- | --- | --- |
| Make my armor stronger at the forge. | **Equipment upgrade** | Compare the same chest piece before and after. Track **Item rarity** separately if it also changes grade. |
| I block more hits with the upgraded shield. | **Block chance** | Count successful blocks out of all eligible hits. Measure damage stopped per block separately. |
| Blocking sometimes stuns the attacker. | **Proc chance** | Count stuns out of successful blocks that can trigger the effect. |
| I get stunned less often behind my shield. | **Stun avoidance** | Count how often the defender avoids a stun. Check the duration of any stun that gets through. |
| My living sword makes parrying easier. | **Parry window** or **Parry chance** | Try an earlier and a later press. If timing stays the same and the game rolls for success, compare the odds for identical inputs. |

[Shield modifiers](https://poedb.tw/us/Block) and [stun avoidance](https://poedb.tw/us/Stun_Avoidance) illustrate separate probabilities. [PlayStation’s combat guide](https://www.playstation.com/en-in/games/stellar-blade/stellar-blade-beginners-guide-to-combat/) gives an example of a parry based on timing. **Living equipment** describes the item in the story. Its actual bonus depends on the game.

“I keep getting hurt but can’t tell I’m injured” calls for **Damage feedback**. Try a visible hit cue with sound muted, then check whether sound alone communicates the hit. If the injury persists, check how the player can tell when it heals. [Xbox’s guidance on sensory cues](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) gives examples.

## Find the playtest note again

A [prompt submission hook](https://learn.chatgpt.com/docs/hooks#userpromptsubmit) can attach a local note before the agent answers. Using that evidence in the answer is **RAG**. If the note says only “better shield,” the agent can decide to search again for “stun on block” and check which fighter was stunned. Choosing that follow-up search is an example of [agentic RAG](https://docs.langchain.com/oss/python/deepagents/retrieval#agentic-rag).

To see which notes came back, inspect the retrieval events in the [agent trace](https://openai.github.io/openai-agents-python/tracing/). Open the matching note to verify what the player actually said.
