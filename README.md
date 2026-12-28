# Dartyl Choc 36, keycaps and thumb levers

## Prints

- [`dartyl/prints/`](dartyl/prints/): left/right cases, bottoms, and USB-C controller holders—one of each per hand.
- [`keycaps/`](keycaps/): cap sets for the Dartyl (Choc V1), a Corne v3 (Akko Penguin) and a Cheapino (Tecsee Medium).
- [`levers/`](levers/): thumb levers for the same three boards, with assembly steps.
- [`PRINT-LIST.md`](PRINT-LIST.md): every keycap and lever file, with quantity, purpose and material.
- [`_archive_lever-keycaps/`](_archive_lever-keycaps/): the original lever files. They don't work on this board; kept for reference and as the source of the new ones.

## Source and original instructions

- [Dartyl source](dartyl/source/) · [holder source](dartyl/reference/things/boards/dartyl_choc/usb_holder.scad) · [left mirror](dartyl/source/usb_holder_left.scad) · [original Dartyl README](dartyl/reference/README.md) · [original Choc board instructions](dartyl/reference/things/boards/dartyl_choc/README.md)
- [Lever build script](levers/source/build_levers.py) · [original lever CAD](_archive_lever-keycaps/source/) · [original lever instructions](_archive_lever-keycaps/reference/README.md)

The original Dartyl instructions describe the 34-key version. This version adds a third thumb key per hand, replaces the curved thumb-to-index base wall (which has no room beside the added key and generated no solid) with a straight one that the bottom plate follows, reduces ring/pinky splay, and adds Choc V1 hotswap cases with M4-attached bottoms.

Use OpenSCAD's CGAL backend when exporting the USB holder source.

## Controller and wiring

Use two [Elite-Pi](https://docs.keeb.io/elite-pi-guide) RP2040 controllers (2 MB flash). They nominally fit the included Elite-C holders, though this has not been test-fitted.

Wire each half's 18 switches directly, plus split data; no matrix diodes are needed. Connect the added thumb switch to a free pin on the [Elite-Pi pinout](https://docs.keeb.io/elite-pi-guide#pinout) and assign it in firmware.

Sources: [diniamo/dometyl-keyboard](https://github.com/diniamo/dometyl-keyboard) (`ade9e48`) and [dohn-joh/keycaps](https://github.com/dohn-joh/keycaps) (`b596da8`).
