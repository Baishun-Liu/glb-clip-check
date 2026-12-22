# GLB clip check

Check a local GLB before wiring it into a Three.js animation controller. Python 3.10+, standard library only.

    python inspect_glb.py hero.glb Idle Walk Attack

Prints the triangle count in the default scene (first scene if unspecified), joint counts per skin and animation names. Missing required names return a nonzero exit status. Counts triangle lists by node instance, without expanding GPU instancing. Use trusted files. This is a metadata check; verify motion, collisions and playback in your engine.

## Example • Coppercap
![Coppercap showing idle, locomotion and a hammer strike in Three.js](Coppercap.gif)

An original mushroom sentinel. The preview was captured after exporting and loading the binary again with Three.js GLTFLoader. Single skinned mesh, rigid joint weights, one small UV palette atlas. The stage and lighting are preview-only.

| Triangles | Joints | Animation clips |
|---:|---:|---|
| 2,396 | 13 | Idle, Walk, Attack |

[glTF validation report](validation.json) · The model itself is not included. The animations are stylized, with in-place movement. No Unreal Engine retargeting has been tested.

## Availability

[Ask about the ready-made Coppercap GLB · USD 9](https://github.com/Baishun-Liu/glb-clip-check/issues/new?title=Coppercap%20GLB%20inquiry&body=Target%20engine%3A%20%0AIntended%20use%3A%20) for non-exclusive use in one game. Includes the textured model and all three clips shown above. No custom edits or engine conversion included.

For a custom character of similar complexity with three short clips, the indicative price is USD 65. Both offers use AI-assisted procedural modeling. Rights, payment and delivery require separate agreement. Issues are public. Please omit personal details and confidential material.
