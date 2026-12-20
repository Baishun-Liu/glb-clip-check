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

AI-assisted procedural character work for browser games. Indicative quote USD 65 for one original low-poly character of similar complexity with three short clips. Scope, rights and delivery subject to separate agreement. [Ask about an asset](https://github.com/Baishun-Liu/glb-clip-check/issues/new) without posting confidential art or contact details.
