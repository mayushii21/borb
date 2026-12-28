# Levers for the thumb keys

Based on [dohn-joh/keycaps](https://github.com/dohn-joh/keycaps). The [original files](../_archive_lever-keycaps) don't work here:
the Dartyl's thumb switches are turned 90°, so the original Choc lever runs out of travel before the switch actuates, and the original MX lever doesn't press a standard MX stem.
These keep the original thumb walls; the hinge, heel, rest stop and MX base are new. On the Dartyl the walls also lean outward, because its outer thumb keys tilt 25° toward the middle one: with upright walls, a wide thumb on the middle key would press both levers too. **Checked in CAD only, not yet test-printed.**

Files, quantities and settings: [PRINT-LIST.md](../PRINT-LIST.md#levers). Keep the layer heights given there: the surfaces that set the rest position sit on that grid. Rebuild all files with [source/build_levers.py](source/build_levers.py).

## Where they sit

A lever replaces the keycap on its switch: pull the cap off, push the lever on. Nothing is added to the board or the case.

- **Dartyl:** the base clips over the switch and rests on the switch's own rim.
- **Corne and Cheapino:** the base slides over the switch and stands on the flat surface the switch is clipped into. On the official Cheapino case that is the top of the case; on the Corne v3 it is the top plate.
  It is 17.6 mm wide, a little narrower than a normal keycap. It doesn't suit a build with no plate, where the switches stand on the bare circuit board.

## Assembly

Per lever: 1 base, 1 paddle, one 0.7 mm steel dressmaker pin (e.g. Dritz size 20) and gel superglue. Choc and MX paddles look alike but have different heels, so keep them apart.

1. Lean the paddle as if the key were fully pressed, slide the heel under the bar, then swing the wall upright. Don't force the bar.
2. Push the pin through lug, paddle and lug. If the paddle's hole is tight, clear it by hand with a 0.8 mm drill bit. Trim the pin.
3. Push the lever straight down onto the switch, wall facing the middle thumb key. It must go all the way down: Choc bases onto the switch's flange, MX bases flat onto the plate (the notches clear the switch's side tabs).
   The Choc base is a press fit, as in the original (up to 0.15 mm tight per side): press evenly on all four sides, not on the paddle.
4. Check before gluing: still at rest, swings freely, and the bump comes at the start of the press.
   - Rattles or has a dead start: Kapton tape on the two outer pads that touch the bar.
   - No bump, or half-pressed at rest: file the top of those two pads slightly.
5. **Glue the pin:** a dab of gel superglue at each end, on the outside of the lugs only.
6. **Glue the base to the switch housing:** with a toothpick, put two small dabs in the gap between base and housing, in the two corners behind the bar (the side away from the thumb wall). Every press pulls the base upward, and friction alone may not hold it.
   Don't glue it to the plate, and keep glue away from the stem. The lever then stays on that switch; both come out of the hot-swap socket together.

## Flat or angled

Flat suits any thumb (checked up to 26 mm wide at the joint). On the Dartyl, the angled pair leaves less room: with a thumb wider than about 24 mm, pressing the middle key all the way down can trigger them.

Angled paddles: looking down at the board, `_right` goes left of the middle thumb key and `_left` goes right of it. Both faces then turn toward you.

## Other switches

| Part | Fits | Doesn't fit |
|---|---|---|
| Choc lever | Choc V1 switches (two-slot stem; stem top 5.7 to 6.1 mm above the plate, up to 3.5 mm travel) | Choc V2 and other low-profile switches with a cross stem |
| MX lever, Akko base | full-height MX switches with the standard Cherry housing: stem top 9.8 to 10.2 mm above the plate, up to 4.0 mm travel | short or low-profile MX switches |
| MX lever, Tecsee base | short MX switches: stem top 6.7 to 7.1 mm above the plate, up to 3.7 mm travel | full-height MX switches |

A stem up to 0.3 mm below its range gives a little free play (tape fixes it). A stem above its range is held slightly pressed: fine on linears, but it eats into a tactile bump.
Sources: Tecsee 6.81 mm from the manufacturer's drawing, Choc V1 5.8 mm from Kailh's drawing. Akko publishes no height for the Penguin: it measures 9.9 mm in Akko's own product renders, and the Cherry standard is 10.2 mm; the base suits both.
On a switch with the full 4.0 mm travel, an angled paddle may stop up to 0.5 mm before the switch does. That is well past the actuation point, so it still works normally.
For any other height, set `CROSS_TOP` in [source/build_levers.py](source/build_levers.py) and rebuild. The paddles stay the same.
Only the three switches in the print list were checked in detail. Others are judged from published dimensions, so print one lever first.
