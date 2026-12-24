# Why did turning the camera take so long?

Suppose a frame took 24 milliseconds when the camera swung past a courtyard wall. The profiler lists HZB, query wait and TSR. Which part was slow? Repeat the same turn at the same output resolution and compare the [render thread and GPU timings](https://dev.epicgames.com/documentation/en-us/unreal-engine/dynamic-resolution-in-unreal-engine). Work on those timelines can overlap. Look at the interval where the next frame stalled before adding up costs.

## Visibility

| What you see or ask | What to check |
| --- | --- |
| “Which surface is in front?” | The **depth buffer** records depth across the screen. A **hierarchical Z-buffer**, often shortened to **HZB**, summarizes that depth at successively smaller sizes. [Epic’s visibility guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/visibility-and-occlusion-culling-in-unreal-engine) shows how the engine tests an object’s bounds against this depth pyramid. |
| “Why draw a chair I can’t see?” | **Frustum culling** can skip chairs outside the camera view. **Occlusion culling** can skip a chair hidden behind the wall inside that view. Turn slowly until the chair comes into view and check when it appears. |
| “Did any part of this box show up?” | A hardware **occlusion query** can test the bounds around the chair. A [sample count](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/RHI/ERenderQueryType) tells the renderer whether any samples passed. If the box shows through the doorway, the chair itself could still be hidden. |
| “The capture says Query Wait.” | A **GPU query wait** means the caller needed an answer before it was ready. Check when the test was sent, when the result was requested and what else the GPU had to finish. [NVIDIA’s worked example](https://developer.nvidia.com/gpugems/gpugems2/part-i-geometric-complexity/chapter-6-hardware-occlusion-queries-made-useful) shows how other drawing can fill the gap. |

A **GPU fence** signals progress through a [graphics queue](https://learn.microsoft.com/en-us/windows/win32/direct3d12/user-mode-heap-synchronization). If the next frame needs to reuse a buffer, check where the renderer waits for that signal. [A premature wait](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/RHI/FRHIGPUFence/Wait) can cause a hitch. A database update waiting for another transaction to release a [row lock](https://www.postgresql.org/docs/current/explicit-locking.html) is **lock contention**.

## Image detail in motion

- **Resolution scaling** sets the size of the image drawn before the final display step. In Unreal, compare the [screen percentage](https://dev.epicgames.com/documentation/en-us/unreal-engine/screen-percentage-with-temporal-upscale-in-unreal-engine) with the output dimensions. **Dynamic resolution** can adjust the scale as the workload changes.
- **Temporal upscaling** uses [information from several frames](https://dev.epicgames.com/documentation/en-us/unreal-engine/temporal-upscalers-in-unreal-engine) to build a larger image. Unreal’s [Temporal Super Resolution](https://dev.epicgames.com/documentation/en-us/unreal-engine/temporal-super-resolution-in-unreal-engine) is one example. In a capture, **TSR** can refer to that reconstruction work. Check the scene render scale with `r.ScreenPercentage`. The separate `r.TSR.History.ScreenPercentage` setting affects the stored history.
- **Motion vectors** describe movement across the image. If a moving railing leaves a ghost, use the [motion visualization](https://dev.epicgames.com/documentation/en-us/unreal-engine/temporal-super-resolution-in-unreal-engine) to check whether its arrows follow the railing. Compare a moving railing and a fixed one under the same camera turn.

## Art checks from the same view

A submerged straw looks bent because of [refraction](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-refraction-in-unreal-engine). Bright, moving lines on the pool floor are [caustics](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-2-rendering-water-caustics). Describe whether the object looks distorted or the light on the floor moves.

When fingers miss a moving handle, check the **IK target** at both ends of its travel. [Inverse kinematics](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprint-two-bone-ik-in-unreal-engine) bends the arm to reach that point. A separate target guides the elbow.

When an artist asks about the mesh budget, distinguish the **triangle count** on a single model from the [triangles processed in a frame](https://docs.unity3d.com/6000.0/Documentation/Manual/RenderingStatistics.html). Count repeated props and check the busiest view.

Try the [lookup questions](../tests/render-queries.json) with other camera moves and scenes.
