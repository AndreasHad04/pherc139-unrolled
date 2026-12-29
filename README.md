# VOLUTA PHerc. 139: a closed scroll from end to end, column after column

[![Columns](figures/columns.jpg)](https://andreashad04.github.io/pherc139/columns/)
*Columns 103 to 106 of 127, ink over papyrus.*

**[Open it in your browser](https://andreashad04.github.io/pherc139/columns/)** and go from column to column with the arrow keys. Or see [the whole strip](https://andreashad04.github.io/pherc139/), [roll it open](https://andreashad04.github.io/pherc139/unroll/) or watch [a film](https://andreashad04.github.io/pherc139/film/).

I unrolled the closed scroll PHerc. 139 into 118 turns with 11,853 cm² from its public X-ray scans. Side by side they make a strip of 9.4 m. The writing stands in columns about 7.3 cm apart, I count 127 from the outside in. 50 are nearly whole, 67 are parts and 10 are nearly gone. The best piece is the end: 47 columns in a row (80 to 126, 3.4 m) with nearly the whole height.

It's not finished. 15% of the papyrus is on none of my turns. About once on every 6 cm of line a turn jumps to the next sheet or cuts a fold short, and on 10% of the surface its number may be wrong.

## New in 1.2

- **The ink.** The team's [ink_canonical_2um](https://huggingface.co/scrollprize/ink_canonical_2um) read every turn in the 2.4 µm scan of this scroll. The maps are the mean of it, Reader V3 and KALAMOS S (these two on the 9.4 µm scan), without a threshold. In the pictures the contrast is set area by area, the plain maps follow in January 2027.
- **Columns as pages**, cut out over the joints between turns. The page says where the left edge is a guess (74 of 127).
- **A strip without wedges.** The turns meet where they touch in the scan.

Meshes and turn numbers are those of 1.1.

## Use a turn

Each turn is a folder in `turns/`, as tifxyz for VC3D on the scan volume 20250728140407 (places are z, y, x in its voxels of 9.362 µm). Every point has a turn number, and `mark.tif` says when not to trust it: 1 papyrus is near, 2 over a hole, 3 stretched, 4 the number may be wrong.

`locate.py` tells on which turns your segment lies. The [release](https://github.com/AndreasHad04/pherc139-unrolled/releases/latest) has the 127 columns as pages and all meshes moved onto the reconstruction 20261223220525.

## How good is it?

- **In 20 random windows.** On 313 cm of line, checked twice, there are 24 jumps to another sheet and 4 folds cut short, 5 of the 28 without a mark. One look misses some, so I say one on every 6 cm.
- **Against the team's 37 wraps**. Half of their points lie within 22 µm of a turn of mine.
- **Against fibres the team traced by hand.** Only 51 to 54% of their length stays within a quarter of a turn. On turns 91 to 118 the numbers are one or two too low above plane 16,500, on turns 1 to 10 about two above plane 18,000.
- **The columns.** From column 80 on the left edges hold: 11 checked again among false ones, all right. Before it the papyrus is too broken. There 62 of the 79 edges are a guess and the count rests on their even distance.
- **The joints.** On 30 of 51 joints with enough writing the lines go on within half a millimetre, by chance it would be 6.
- **The ink** comes from three models, and they also mark some fibres and cracks. Read from the back, a written piece of turn 35 comes out 0.6% dark instead of 6.1%. Near the core it's 1.6% against 2.0%, so single marks there mean nothing. 33 fields (87 cm²) are dark all over (`ink_dark_fields.csv`).

![Strip](figures/strip.jpg)
*The whole strip, outermost turn top left, core bottom right. Colours mark doubtful places.*

## More

- [METHOD.md](https://github.com/AndreasHad04/voluta/blob/main/METHOD.md) says how it's made, [NOTES.md](NOTES.md) has every measurement and file, `columns.csv` every column.
- Others on this scroll: [layerslip](https://github.com/cwklurks/layerslip), [OneSheet](https://github.com/praysimanjuntak/onesheet), [sheetwalk](https://github.com/musicowololo-source/sheetwalk), [turncount](https://github.com/YKZidan/turncount), [the ink of the sheet before w047](https://github.com/rotem4997/pherc0139-missing-sheet-ink). Thanks to them, Forrest and the team.

Scripts are MIT, the rest is CC BY-NC 4.0 like the scans. The program follows in January 2027.
