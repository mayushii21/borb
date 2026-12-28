# Print list

Quantities include spares. One STL = one part. Print at 100% scale, in the orientation of the file for the levers.

## Dartyl Choc 36: Kailh Choc V1 (Golden Kiwi)

Three alternative cap sets; each covers all 36 keys on its own. `keycaps/dartyl-choc/`

| Set | File | Qty | For |
|---|---|---|---|
| KLP Lamé | `klp-lame/Choc_Stem_Choc_Size_Normal.stl` | 40 | all 36 keys + 4 spare |
| | `klp-lame/Choc_Stem_Choc_Size_Normal_Homing.stl` | 3 | index home keys + 1 spare |
| | `klp-lame/Choc_Stem_Choc_Size_Thumb_90deg.stl` | 7 | 6 thumb keys + 1 spare (thumb switches sit turned 90°, hence this file) |
| Chicago Steno | `chicago-steno/chicago-steno_R3_silent-fix_+1.1mm.stl` | 33 | 30 finger keys + 3 spare |
| | `chicago-steno/chicago-steno_Convex-1U_silent-fix_+1.1mm.stl` | 7 | 6 thumb keys + 1 spare |
| | `chicago-steno/chicago-steno_R3-Homing_silent-fix_+1.1mm.stl` | 3 | index home keys + 1 spare |
| LPX (files not in the public repo) | `lpx/lpx_silent-fix_+0.5mm.stl` | 40 | all 36 keys + 4 spare |
| | `lpx/lpx-homing_silent-fix_+0.5mm.stl` | 3 | index home keys + 1 spare |

The +1.1 / +0.5 mm versions sit higher so the cap doesn't hit the silent switch's housing. Their legs are sized for resin.

## Corne v3: Akko Penguin (standard MX height)

`keycaps/corne-akko-penguin/`: 59 caps. Quantity and position per file: [`ORDER.txt`](keycaps/corne-akko-penguin/ORDER.txt).

## Cheapino: Tecsee Medium (short MX switch)

`keycaps/cheapino-tecsee-medium/`: 59 caps, 42-key set. Quantity and position per file: [`ORDER.txt`](keycaps/cheapino-tecsee-medium/ORDER.txt).
Same shapes with a 3.4 mm longer stem. **Not interchangeable with the Akko files.**

## Levers

For the two thumb keys either side of the middle one, both hands. Each lever = 1 base + 1 paddle + 1 pin. Flat and angled are alternatives on the same base.

| File in `levers/` | Qty | For |
|---|---|---|
| `dartyl-choc/choc_lever_base.stl` | 9 | Dartyl: 4 flat + 4 angled + 1 spare |
| `dartyl-choc/choc_lever_paddle_15mm.stl` | 5 | flat wall: 4 + 1 spare |
| `dartyl-choc/choc_lever_paddle_angled17mm_right.stl` | 3 | angled, key **left** of the middle one: 2 + 1 spare |
| `dartyl-choc/choc_lever_paddle_angled17mm_left.stl` | 3 | angled, key **right** of the middle one: 2 + 1 spare |
| `mx/mx_lever_base_akko_penguin.stl` | 9 | Corne: 4 flat + 4 angled + 1 spare |
| `mx/mx_lever_base_tecsee_medium.stl` | 9 | Cheapino: 4 flat + 4 angled + 1 spare |
| `mx/mx_lever_paddle_15mm.stl` | 10 | flat wall, 4 + 1 spare per board |
| `mx/mx_lever_paddle_angled17mm_right.stl` | 6 | angled, left of the middle key: 2 + 1 spare per board |
| `mx/mx_lever_paddle_angled17mm_left.stl` | 6 | angled, right of the middle key: 2 + 1 spare per board |

Choc and MX paddles look alike but have different heels; keep them apart.
Not printed: 0.7 mm steel dressmaker pins (24 needed, e.g. Dritz size 20, 1-1/4") and gel superglue.

**Totals:** 254 caps (Dartyl 136, Corne 59, Cheapino 59) and 60 lever parts (Dartyl 20, MX 40).

## Materials

| Parts | Process |
|---|---|
| All caps | ABS-like resin, 0.03–0.05 mm layers, solid. Supports on the bottom rim only: none on the top face, in the stem socket or on the legs. No sanding finish. If the print service warns about walls under 1 mm, accept it: these designs are that thin and print fine in resin. |
| Lever bases | PLA, FDM, 0.4 mm nozzle, 0.2 mm layers, **no supports**, as oriented in the file |
| Lever paddles | PLA, FDM, 0.4 mm nozzle, 0.1 mm layers (first layer 0.2), automatic supports (30°), as oriented in the file |

Keep those lever layer heights: the surfaces that set the rest position sit on that grid. The original author's full OrcaSlicer settings are in
[`_archive_lever-keycaps/source/`](_archive_lever-keycaps/source/) (`lever_base_…3mf`, `lever_keycap_…3mf`); swap in the new STL and keep the settings.
