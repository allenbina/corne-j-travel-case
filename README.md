# Corne-J travel case

A 3D-printed, felt-lined travel case for the PandaKB **Corne-J Choc** wireless split keyboard. The two
halves stack bottom to bottom around a felt-covered divider, and one Velcro strap holds it shut. Each
half is held by its rim, so the keycaps, screens and joystick are meant to hang clear of the plastic.

![Cutaway of the closed case](docs/cutaway.png)

**Status: test stage.** Nothing has been printed yet. The fit was checked on the computer against
PandaKB's own case files. There has been no drop or strength test.

## Does it fit my board?

It is made for PandaKB's stock Corne-J Choc case: about 138.3 x 97.4 mm per half, with a joystick and no
knob. It is not for the Corne-J MX, which is larger, or for other Corne boards. The Corne-J Choc uses
Choc switches at 19 mm spacing, so cases for Choc-spaced Cornes are likely to be too small for it.

## You need

- About 165 g of filament for the case, and 13 g for the test ring. PETG is what it was designed around.
- Craft felt, about 1.2 mm thick, and spray glue
- One Velcro strap, 20 mm wide and 40 cm long

## Print

| File | What is in it |
|---|---|
| `print/test-ring.3mf` | A thin ring that tests the outline and ledge. **Print this first.** |
| `print/corne-j-case-all-plate-1.3mf` | Both shells, which are mirror images |
| `print/corne-j-case-all-plate-2.3mf` | The divider and another test ring |

- The shells are about 147 x 108 x 28 mm each. The plates are laid out for a 256 mm bed.
- No supports should be needed. Shells print roof down, with 3 walls and 15% infill.

## Put it together

1. Glue felt in the test ring and try both halves. The ring does not test the total height.
2. If they fit, print the rest. Line the side walls and ledges of both shells, and both faces of the divider.
3. Lay one half keys down in a shell, then the divider, then the other half keys up.
4. Add the top shell and strap it between the ribs. The divider lines up the two shells, so don't leave it out.

## Fit checklist

- [ ] Both halves drop into the felt-lined test ring without forcing
- [ ] No keycap is higher than the joystick, or wider than 18 mm
- [ ] The case closes without pressing any keys
- [ ] Nothing rattles. If it does, add a second layer of felt to the divider

## Sizes it assumes

| Size | Value |
|---|---|
| Felt thickness | 1.2 mm (a guess, so measure yours) |
| Case bottom to joystick top | 18 mm (measured) |
| Height allowed for rubber feet | 3.5 mm (measured about 2.5 mm) |
| Case bottom to rim | 10 mm, and 13.4 mm beside the screen |

Closed, it is about 147 x 108 x 56 mm without the strap.

## Files

| Path | What it is |
|---|---|
| `print/` | Files ready to slice |
| `design/` | Editable design source (Partdown, for Claude's 3D Builds) |
| `scripts/generate_design.py` | Writes the part files: `python scripts/generate_design.py design` |
| `scripts/trace_outline.py` | Prints a case STL's outline at several heights |
| `scripts/check_mesh.py` | Reports the size, volume and open edges of a 3MF |

`generate_design.py` overwrites the part files, so make lasting changes there. To change the felt
thickness, change it in every part, and update the strap's `height` and the `middle` height in the
assembly to match. The print files then have to be exported again from 3D Builds.

The last two scripts need numpy (`pip install -r requirements.txt` in a virtual environment).

## Credits and license

The outline was traced from PandaKB's
[corne-j-keyboard-case](https://github.com/PandaKBLab/corne-j-keyboard-case), licensed
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Their files are not included here.
This project uses the same license, so no commercial use. It is not affiliated with PandaKB.

Designed with Claude.
