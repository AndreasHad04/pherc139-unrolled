# Notes on VOLUTA PHerc. 139, version 1.2

The [README](README.md) is the short version. The meshes, the turn numbers and the marks are those of version 1.1, the ink, the strip and the columns are new.

**This is not a finished scroll.** 15 % of the papyrus is on none of the turns (11 % when the second layers
count too). A turn jumps onto the neighbouring sheet or cuts a fold short about once on every 6 cm of line, 8 % of the surface runs over holes where no sheet was
found, 2 % is stretched, and on 10 % the number of the turn is in doubt. The last three are marked, node by node.
Look at the spot in the scan before you build on it.

**The sheets lie in the old scan volume 20250728140407 (9.362 um).** On the new reconstruction 20261223220525 they do not fit: there 26 % of
their area lies more than one sheet beside its place, 4.7 % more than two. If you work on the new volume, move them first with
[HARMOS](https://github.com/AndreasHad04/vctomo-align), transform `PHerc0139`, or
take `PHerc0139_on_20261223220525.zip` of the [release](https://github.com/AndreasHad04/pherc139-unrolled/releases), where every mesh is moved already. In 10 windows drawn by lot the moved
turns lie on the same strands as before.

[![The unrolled strip of PHerc. 139 with ink, doubtful places in colour](figures/strip.jpg)](https://andreashad04.github.io/pherc139/)

*The whole strip in 7 rows, from the outermost turn (top left) to the core (bottom right), with the numbers of the turns. In colour what this set doubts itself: violet lies over a hole, yellow is stretched, orange is where the number is in doubt. A place without colour can be wrong too. The dark strokes are the output of the ink models. Dark patches with borders that no writing has (turns 22 to 25, the top of turn 32, the lower part of turn 37) are places where the surface or the reading is off.*

In the browser, nothing to install: [column after column](https://andreashad04.github.io/pherc139/columns/) and [the whole strip](https://andreashad04.github.io/pherc139/).

https://github.com/user-attachments/assets/630415f4-aad7-48d4-8c47-1ac0206b20dc

*From the closed scroll to the text in 66 seconds, with the ink of version 1.1 and the turns as they were before the jumps were cut out (2.7 % more area, so the film says 12,182 cm2 and 14 % missing). Watch it in [full quality](https://andreashad04.github.io/pherc139/film/) or take it [in 4K](https://github.com/AndreasHad04/pherc139-unrolled/releases/download/v1.1/pherc139_film_4k.mp4). The scroll, the papyrus and the ink are the data of this release, only the light, the colours and the table are added.*

## Why

PHerc. 139 is a carbonised scroll that is still rolled up. A voluta is one turn of a rolled papyrus. Sheets are usually traced by hand
or from a hand set seed, piece by piece. I wanted to know what happens when all sheets of the whole scroll are counted at once, without a traced wrap or a seed, and where that breaks. The only thing set by hand is the centre line of the scroll, a file of the Vesuvius Challenge.

## What I tried

1. **Winding phase.** The public winding surface model v3 runs on the whole masked scan in 192 voxel tiles every 96 voxels. In
   every tile its phase is a whole number on each sheet, but each tile starts counting anywhere.
2. **One number for every sheet.** All steps from sheet to sheet that the tiles see are solved together for the whole scroll,
   64.7 million points. New in 1.1: a number that no sheet carries costs something, and so does moving a point away from the
   first count.
3. **Laying flat.** The points of one turn are laid into the plane as rigidly as possible, then every node is set onto its sheet
   again. Where two layers carry one number (folds, crushed places) the smaller one goes into `second_layers`,
   where it lies 48 um or more beside its turn.
4. **Over holes.** A turn runs on over a hole when the papyrus on both sides carries its number. These places are marked.
5. **Cutting jumps.** Also new in 1.1. The way from every point of a turn to the next one is measured across the layers of the scan. A sheet
   with its gap is about 10 voxels thick, so a way of 10 voxels or more across the layers (9 where a point between them is missing) means
   that the surface has left its sheet. There it is cut, and what lies beside the cut is marked as doubtful. This asks only the scan, not
   the winding model that made the count. What lay on the wall of the scroll case went out too (21.6 cm2). The surface shrank by 329 cm2, 2.7 %, a good part of it steep steps between two sheets, and the
   papyrus that has a turn within 75 um went from 86.2 to 85.0 %.
6. **Ink, new in 1.2.** Three models read every turn. The [ink_canonical_2um](https://huggingface.co/scrollprize/ink_canonical_2um) of the Vesuvius Challenge reads the 2.4 um scan of this scroll (20260102150214), with the turns moved there. Reader V3 and KALAMOS S read the new reconstruction of the 9.4 um scan (20261223220525). The maps are the mean of their three answers (of the logits), without a threshold and with nothing painted in. In the pictures, on the pages and in the figures the contrast is set area by area: every model loses its local background (a bell of 2.4 mm) and is put on its local spread, with a floor so that the grain of empty papyrus stays faint.
7. **The strip, new in 1.2.** Every turn is drawn out or pushed together a little, so that its two ends meet the neighbours where they touch in the scan. Before that the wedges between two turns were 4.4 mm wide on average. 103 of the 117 joints are closed like this. The 14 outermost pairs don't touch, there the gaps stay. Where the scroll is broken across, the parts have moved against each other, and there they stand a step apart.
8. **Columns, new in 1.2.** Lines of writing begin at one edge, so at the left edge of a column the ink of all lines steps up behind a gap. The edges are the best row of such steps about 7.3 cm apart over the whole strip. 74 of the 127 edges are a guess, 62 of the 79 before column 80 and 12 of the 48 from it on. 50 edges with a clear step were checked again, mixed with 14 false ones. From column 80 on 11 of 11 hold. Before it 17 of 39 hold, 1 is wrong and 21 cannot be told, the papyrus is too broken there. 1 of the 14 false ones was taken for right. So before column 80 only the edges that held are called seen, and the count there rests on the even distance.

What goes in besides the scan: the winding model and the centre line of the scroll, set by hand, that the Vesuvius Challenge publishes, and the three ink models. The code follows under MIT in January.

## What came out

118 flat meshes, one a turn, 11,853 cm2 over the whole height (17.9 cm, planes 1,404 to 20,514 of the 9.362 um scan). Side by side they are a strip of 9.4 m with the gaps of the torn outer turns, 7.8 m without them. For the most part the lines follow the sheets. These are the places where they do not:

![A plane of the scan with the turns drawn in, jumps circled](figures/cross_section.jpg)

*Plane 10,643 of the scan, left as it is, right with the turns drawn in (blue and green in turn, marked places in the colours of the first
picture). Below, the framed 5.2 mm, there the turns are thin dots so that the scan under them stays visible. Every line in this piece was gone through one by one, enlarged. The 25 circles are places where a line steps sideways, mostly onto the
neighbouring sheet, or stays off the papyrus for 0.3 mm or more. 16 of them carry a mark of the set, 9 do not. The piece was not picked: it lies halfway out,
right of the centre, on the plane in the middle of the scroll.*

- **Jumps.** Where the sheets are pressed or fan out, a turn can change its sheet, and the marks catch only a part of it. How many are left stands
  [below](#how-i-measured).
- **Beside the core.** In this plane the turns 24 to 28 zigzag through air where a turn begins and ends, right of the core. It is marked as stretched.
- **What is missing.** 15 % of the papyrus is on none of the turns, 11 % not on the second layers either (measured on 12 planes,
  papyrus is every voxel above the Otsu level of the scan). The first three turns are small pieces.
- **How many turns.** The outermost place has number 118, version 1.0 had 108. 111 is the upper end of what was counted along rays in the notes of
  [spiral-fit-repair](https://github.com/TAUIL-Abd-Elilah/spiral-fit-repair/blob/main/docs/inputs.md), and these notes say that such a count is often too low.
  So I looked for numbers of mine that are no turns. No number is left out over half of the height, as a glued joint counted as a turn would be, and
  the team's wraps w023 to w059 lie on turns with their own numbers, at most one apart. On 113 lines traced by hand that run round the scroll,
  182 rounds in all, the number grows by 0.10 ± 0.07 too much a round, so a few numbers too many are still possible.
- **Where the numbers don't hold.** A fibre that the team traced by hand stays in one sheet, so its number has to stay the same from bottom to top.
  I tested that with 917 of them. On turns 11 to 70 it does. On turns 91 to 118 the numbers are one or two too low above plane 16,500, on turns 1 to 10
  about two too low above plane 18,000. On turns 71 to 90 about one fibre in three is one too high below plane 9,000. The next version mends it.
- **A place I cannot decide.** Around z y x 3120 3380 1852 a pack of turns may slip by one sheet. The winding model sees no slip
  there, so it may slip itself. cosmic-glitch cut [sections of it](https://github.com/cosmic-glitch/pherc139-sections). Look there before
  you build on turns 39 to 47 at that height.
- **Columns.** Of 127 columns 50 are nearly whole (88 % of the page or more has papyrus), 67 are parts and 10 are nearly gone (under a quarter). Columns 80 to 126 are 47 nearly whole ones in a row, 3.4 m. Turn 118 is only shreds and stands before the first column. At columns 76 to 79 the turns don't fit together: the lines begin some 3 cm later than they should, so page 76 is 3 cm too wide and page 79 2.5 cm too narrow. I don't know yet which of the turns 63 to 67 is at fault. `columns.csv` has every column with its share.
- **Joints.** I took the mean ink 1 to 6 mm left and right of every joint, line by line, and moved the two sides against each other by up to 6 mm. 51 joints have enough writing on both sides. On 30 of them the best fit lies within half a millimetre of where I put them, by chance it would be 6. The two sides agree with r = 0.12, inside a turn, where nothing was joined, with 0.25, moved by half a line with 0.0.
- **Ink.** It is what the models see and no reading. They also mark some fibres and cracks. To see how much, I read two places from the back too, with the layers in reverse, where no writing can stand. On a written piece of turn 35 (39 cm2) 6.1 % of the clear picture is dark from the right side and 0.6 % from the back (dark means over two thirds of the scale). On turn 11 near the core, where little writing is left, it is 2.0 % and 1.6 %. So near the core a single dark mark means nothing, rows do. 33 fields with 87 cm2 are dark all over, hardly a letter stands out there (`ink_dark_fields.csv`). Labelled pieces of this scroll were part of the training of two of the three models, so they do better here than on a scroll they never saw.

![Turn 35, the same place from the front and from the back](figures/front_and_back.jpg)
*A piece of turn 35, ink of the three models. Left from the front, right the same place from the back.*
- **Marks.** `mark.tif` in every mesh folder and `doubtful/` as pictures: 80 % of the area was found on papyrus, 8 % is a bridge over a
  hole, 2 % is stretched more than 1.5 times, and on 10 % the number is in doubt: on 5.8 % the winding model contradicts it, the other 4.3 % lie
  beside a cut or where the surface slants across the layers. `doubtful.csv` has the shares of every sheet.

**The sheet before w047.** Several people found that the published wraps repeat a sheet at w045 and w046 and leave out the real one before
w047: nerln in [villa #1547](https://github.com/ScrollPrize/villa/issues/1547), EconLearn in
[#3060](https://github.com/ScrollPrize/villa/issues/3060), mrluker in
[#3076](https://github.com/ScrollPrize/villa/issues/3076). andreaenea0, Interleaf and rotem4997 traced or read parts of it.
This count, which did not start from it, says the same: w045 and w046 lie on the same two turns, 44 and 45, and
w047 on 46 and 47. w041 and w042 lie on one sheet too, over 72 % of their common places. Between w033 and w037 it was the other way round:
there the published wraps counted two sheets more than version 1.0, and they were right.

![The sheet before w047 in the scan](figures/sheet_before_w047.jpg)

*The same place with the published wraps (left) and with version 1.0 of this unrolling (right). Its turns 42 to 46 are 44 to 48 now.*

## How I measured

**Fibres traced by the team.** The Vesuvius Challenge team followed fibres through this scroll by hand. A fibre lies in one sheet, so
its winding number should not change along the way. The program of [Abd Elilah Tauil](https://github.com/TAUIL-Abd-Elilah/spiral-fit-repair), used unchanged, says how much of the
length stays within a quarter of a winding.

| | version 1.0 | version 1.1 |
|---|---|---|
| slices 8,000 to 11,000 | 43.1 % | 50.9 % |
| slices 5,320 to 7,980 | 46.2 % | 54.2 % |

So nearly half of the length still fails. Part of that is the test: two sheets lie 12.6 voxels apart in the middle, a quarter of a winding is
3 voxels, and the hand points run anywhere in the thickness of the sheet. Nobody knows yet how close to 100 % a perfect unrolling would come.
It is also no clean hold out. No fibre went into the count, but the fibres helped to choose between eight settings of the solver (how long it runs, what an empty number costs, what it costs to move a point),
and I looked at them over the whole height. In these two windows the first and the last setting differ by 1.1 and 0.1 points.

**Windings that somebody else put right.** With [layerslip](https://github.com/cwklurks/layerslip) cwklurks undid the sheet switches in ten published windings, w040 to w049.
Two neighbours of these should lie one turn apart. I looked up every point of the [ten](https://huggingface.co/datasets/connaaa/PHerc0139-windings-40-49-layerslip) in both versions, the numbers are the mean of the nine pairs:

| | version 1.0 | version 1.1 |
|---|---|---|
| one turn apart | 88.8 % | 89.4 % |
| on the same turn | 7.0 % | 6.6 % |
| a turn left out between them | 3.8 % | 3.7 % |

These windings are wrong in places themselves, and they only cover the turns 38 to 50.

**Places by lot, gone through one by one, twice.** The seed was written down first, then 20 windows of 5 x 5 mm across the scroll were drawn by lot over all turns and
heights. In each window every line was followed enlarged, about 40 of them, and the list was closed before the marks of the set were opened. Then every
line was pulled straight and gone through again without the first list, and where the two lists differ the places were looked at a third time. The last two rows are measured in the same windows: where does a line stay 19 um or more away from all papyrus for 0.3 mm or more?

| the same 20 windows | before the cut | after the cut |
|---|---|---|
| line followed | 320 cm | 313 cm |
| jumps onto a neighbouring sheet | 36 | 24 |
| folds cut short | 7 | 4 |
| both kinds without a mark | 8 | 5 |
| runs off the papyrus, measured | 188 | 160 |
| line in these runs | 9.2 cm | 7.5 cm |

So the list has a jump or a fold cut short about every 11 cm. At 70 more places the papyrus is pressed so hard that no border between the sheets can be seen, those are not counted.
One look does not find them all: the first had 38 of the 43 before the cut, the second 29, and 24 are in both lists. If each look misses by chance, that makes about
46 before the cut and 30 after it, and this is what stood here at first. The 30 are probably too low.
On 26 December two programs that do not know the list searched the same lines, one by the scan and the winding model, one by the direction of the fibres. At 15 places both pointed at something that no look had marked. I mixed these 15 with 36 others and went through all of them twice more without names. At 2 of the 15 both looks saw a jump, at 6 more one of them saw a jump or a cut fold. Of 20 places drawn by lot none was a jump or a cut fold for either look. The two programs together had found only 5 of the 28 on the list, so most of what they do not find is missing on the list as well. That makes about 55 jumps and cut folds on the 313 cm, one every 6 cm or so. The margin is wide (30 to 110), because only 5 places were found both ways. `by_lot_search.csv` has the 15 places with both answers.
`by_lot.csv` has every place on the list with its coordinates in the scan. Somebody else may count a few more or less.

**My own tests.** They are quick and they are mine, so read them with care:

| | version 1.0 | version 1.1 | what it cannot see |
|---|---|---|---|
| papyrus that has a turn within 75 um | 75.6 % (81.1 % with the second layers) | 85.0 % (88.5 %) | whether it is the right turn |
| surface within 19 um of papyrus | 93.8 % | 94.1 % | a jump that lands on the next sheet |
| surface that repeats another turn (within 28 um) | 1.0 % | 0.1 % | a turn left out |
| a turn changes its sheet, places 0.45 mm apart, by the winding model | 0.83 % | 0.15 % where papyrus was read, 0.36 % with the bridges | what the winding model gets wrong, it made the count too |
| the next turn out is not the next sheet, by the winding model | 11.2 % | 3.8 % | the same |
| doubtful by an older test (does the papyrus between two turns weigh as much as one sheet, does a mesh cross between layers) | 26 % | 31 % | whether the count or the test is wrong |

The last row got worse. (The 21 % in the README of version 1.0 came from another rule.)

**Pictures on their meshes.** Every picture was compared with the scan read at the nodes of its mesh: median correlation 0.597,
lowest 0.302, none fits better anywhere else.

## What did not work

- **Version 1.0 counted too few.** It had pressed neighbouring sheets into one number, most of all in the upper half and near the rim. That is why
  the turns from 33 outwards have new numbers now.
- **Letting the solver run longer.** The fibres looked about as good and the scroll grew: 123 turns with 59.4 % of all fibre length within a quarter winding, 130 turns with 57.6 %,
  against 115 with 59.2 % in the count that was kept (all before the sheets were cut). A number without a sheet cost nothing there, so the solver invented turns.
  The fibres alone do not see that.
- **Judging it by the winding model.** The model that made the count finds few of its own mistakes. The circles above were found by going
  through the lines one by one, and the cuts ask the scan alone.

## What you can do with it

- **Go through it like a book.** The [pages](https://andreashad04.github.io/pherc139/columns/) show column after column, in the order it was read.
- **Look around.** The [strip](https://andreashad04.github.io/pherc139/) goes from the whole scroll down to single letters. Turn
  the ink and the doubtful places on and off, click a letter to get its place in the scan and a link to that view, or type a scan coordinate and land on the sheet there.
  The [second page](https://andreashad04.github.io/pherc139/unroll/) opens the closed scroll with a slider, turn by turn.
- **Open a turn in VC3D**, or in any tool that takes a published segment. Every folder in `turns/` is a plain tifxyz on volume
  20250728140407. `mark.tif` beside it says for every node what stands behind it.
- **Find out where your own segment lies.** `python locate.py turns my_segment` lists the turns it lies on, so you see if it
  changes sheet on the way. `python locate.py turns 5200 3000 2600` does the same for one point, and `--csv numbers.csv` writes a winding number for every node.
  Over all 37 published wraps a node lies 22 um (median) from the turn it is on, and 84 % of the nodes are safe (their turn within 45 um, the next one at least
  twice as far), from 76 % in w035 to 94 % in w023.
- **Compare with the published wraps.** `python get_wraps.py wraps`, then `python compare_wraps.py turns wraps out.json` (needs numpy, scipy, tifffile and opencv-python).

## Other sets of this scroll

[layerslip](https://github.com/cwklurks/layerslip) by cwklurks undoes sheet switches in traced surfaces on one processor core. Its
[ten windings](https://huggingface.co/datasets/connaaa/PHerc0139-windings-40-49-layerslip) are the published w040 to w049 with their switches undone, so if you work on those, take these ten. Version 1.0 and `locate.py` served
as an outside check there: by these turn numbers 64 % of the area lay on its own sheet before and 95 % does after. Thank you for putting them to use.

[OneSheet](https://github.com/praysimanjuntak/onesheet) by lazyyboyyy cuts traced surfaces into pieces that stay on one sheet. Its cuts of the 37 published windings are judged by the turn numbers of version 1.1, without the
places where I doubt the number ([how, and what came out](https://github.com/praysimanjuntak/onesheet/blob/main/docs/unwrapping.md)).

The 37 wraps w023 to w059 of the Vesuvius Challenge (the [table at the end](#every-turn) says which lies on which turn), [sheetwalk](https://github.com/musicowololo-source/sheetwalk) by musicowololo-source with the
whole scroll, [turncount](https://github.com/YKZidan/turncount) by Youssef Zidan, and the
[ink of the sheet before w047](https://github.com/rotem4997/pherc0139-missing-sheet-ink) by rotem4997.

## Files

| path | content |
|---|---|
| `turns/PHerc0139_t001` to `t118` | one tifxyz a turn, a node every 16 voxels, coordinates in the 9.362 um volume 20250728140407, and `mark.tif` (1 read, 2 over a hole, 3 stretched, 4 number in doubt) |
| `second_layers/` | 209 smaller pieces (545 cm2 by grid points, 477 by full squares) where a second layer carries the number of a turn |
| `ink/`, `pictures/` | the ink of every turn and second layer alone and over the papyrus, both new in 1.2, made clear area by area, 37 um a pixel. Row r, column c of the mesh is pixel (4c, 4r). Where the torn edges of two turns overlap on the strip (0.6 % of the surface) the picture of the odd turn shows the even one |
| `doubtful/`, `doubtful.csv` | the marks as pictures on the grid of the mesh (0 nothing, 90 found on papyrus, 150 over a hole, 200 stretched, 255 the number is in doubt) and their share for every sheet |
| `columns.csv` | the columns of writing: left edge in cm from the core, width, turns, share of the page that is left, whether the edge is seen or a guess, share with a doubtful number |
| `ink_dark_fields.csv` | fields that are dark all over: turn, place on the mesh and in the scan, size, share of dark. Leave them out if you train on this ink |
| `turns.csv` | area, height, old number, published wraps and what the winding model says about every turn |
| `published_wraps.csv` | the 37 published wraps: turns, winding numbers from and to, distance to the turn, sheets and gap to the next wrap |
| `locate.py`, `centre.csv` | which turns a point or a segment lies on, the centre line of the scroll it uses for the winding number |
| `by_lot.csv` | the 43 jumps and cut folds in the 20 windows drawn by lot: place in the scan, which look found it, whether it is still in this version and whether a mark stands within 0.15 mm of it |
| `by_lot_search.csv` | the 15 places of the later search in the same windows: window, turn, place in the scan 20250728140407, what each of the two looks saw |
| `get_wraps.py`, `compare_wraps.py` | fetch the published wraps and measure them and the turns on one grid |
| [releases](https://github.com/AndreasHad04/pherc139-unrolled/releases) | the meshes as zip files (turns, second layers, and all of them moved onto the new reconstruction 20261223220525), the 127 columns as pages, the film in 4K. The ink of every turn at 9.4 um a pixel follows in January 2027 |
| `figures/` | the pictures of this page. `sheet_before_w047.jpg`, `w046_changes_sheet.jpg` and `w047_changes_sheet.jpg` are from version 1.0 and carry its numbers, there a turn has two more now |

## Every turn

<details><summary>Old number, new number and published wraps, one line a turn</summary>

| new number | number in 1.0 (share of the common part) | published wraps on it | cm2 | read | over holes |
|---|---|---|---|---|---|
| 1 | 1 (62 %) | none | 2.1 | 90 % | 3 % |
| 2 | 2 (48 %) | none | 7.0 | 86 % | 3 % |
| 3 | 3 (46 %) | none | 14.4 | 82 % | 3 % |
| 4 | 4 (47 %) | none | 20.0 | 88 % | 3 % |
| 5 | 5 (52 %) | none | 23.5 | 93 % | 1 % |
| 6 | 6 (52 %) | none | 26.2 | 92 % | 2 % |
| 7 | 7 (53 %) | none | 28.8 | 94 % | 0 % |
| 8 | 8 (53 %) | none | 31.7 | 93 % | 1 % |
| 9 | 9 (52 %) | none | 34.3 | 92 % | 2 % |
| 10 | 10 (57 %) | none | 36.7 | 87 % | 5 % |
| 11 | 11 (56 %) | none | 39.3 | 88 % | 3 % |
| 12 | 12 (60 %) | none | 45.5 | 92 % | 2 % |
| 13 | 13 (56 %) | none | 53.1 | 93 % | 1 % |
| 14 | 14 (57 %) | none | 57.9 | 94 % | 1 % |
| 15 | 15 (55 %) | none | 60.8 | 92 % | 2 % |
| 16 | 16 (56 %) | none | 65.1 | 92 % | 1 % |
| 17 | 17 (54 %) | none | 66.7 | 88 % | 3 % |
| 18 | 18 (49 %) | none | 70.0 | 85 % | 6 % |
| 19 | 19 (47 %) | none | 70.6 | 76 % | 12 % |
| 20 | 20 (55 %) | none | 72.2 | 80 % | 8 % |
| 21 | 21 (56 %) | none | 77.2 | 91 % | 2 % |
| 22 | 22 (58 %) | w023 | 80.1 | 92 % | 3 % |
| 23 | 23 (60 %) | w023, w024 | 82.5 | 92 % | 3 % |
| 24 | 24 (61 %) | w024, w025 | 83.4 | 88 % | 4 % |
| 25 | 25 (60 %) | w025, w026 | 87.3 | 91 % | 2 % |
| 26 | 26 (57 %) | w026, w027 | 89.0 | 85 % | 6 % |
| 27 | 27 (61 %) | w027, w028 | 91.1 | 82 % | 8 % |
| 28 | 28 (60 %) | w028, w029 | 93.4 | 88 % | 3 % |
| 29 | 29 (61 %) | w029, w030 | 95.2 | 80 % | 11 % |
| 30 | 30 (58 %) | w030, w031 | 98.4 | 85 % | 5 % |
| 31 | 31 (55 %) | w031, w032 | 99.6 | 81 % | 7 % |
| 32 | 32 (41 %) | w032 | 101.2 | 76 % | 11 % |
| 33 | 34 (30 %) | w033 | 103.6 | 76 % | 11 % |
| 34 | 33 (36 %) | w034 | 104.6 | 77 % | 10 % |
| 35 | 33 (29 %) | w035, w036, w034 | 105.4 | 69 % | 16 % |
| 36 | 34 (49 %) | w036, w037 | 107.5 | 69 % | 14 % |
| 37 | 35 (53 %) | w037, w038 | 109.2 | 78 % | 10 % |
| 38 | 36 (62 %) | w038, w039 | 111.8 | 85 % | 6 % |
| 39 | 37 (61 %) | w039, w040 | 115.3 | 89 % | 3 % |
| 40 | 38 (60 %) | w040 | 117.7 | 81 % | 10 % |
| 41 | 39 (62 %) | w041, w042, w043 | 119.1 | 81 % | 8 % |
| 42 | 40 (65 %) | w043, w042, w044 | 121.4 | 81 % | 10 % |
| 43 | 41 (66 %) | w044, w043 | 124.1 | 86 % | 5 % |
| 44 | 42 (68 %) | w044, w045, w046 | 125.6 | 83 % | 8 % |
| 45 | 43 (71 %) | w046, w045 | 126.5 | 88 % | 4 % |
| 46 | 44 (67 %) | w047 | 129.0 | 87 % | 5 % |
| 47 | 45 (70 %) | w047, w048 | 130.9 | 82 % | 8 % |
| 48 | 46 (70 %) | w048, w049 | 132.6 | 83 % | 6 % |
| 49 | 47 (67 %) | w049, w050 | 135.5 | 86 % | 5 % |
| 50 | 48 (66 %) | w051 | 136.4 | 82 % | 8 % |
| 51 | 49 (66 %) | w052 | 137.3 | 84 % | 6 % |
| 52 | 50 (60 %) | w053 | 138.2 | 81 % | 8 % |
| 53 | 51 (60 %) | w054 | 139.9 | 81 % | 8 % |
| 54 | 52 (59 %) | w055, w054 | 142.3 | 79 % | 9 % |
| 55 | 53 (62 %) | w056, w055 | 141.7 | 79 % | 9 % |
| 56 | 54 (66 %) | w057 | 143.7 | 81 % | 8 % |
| 57 | 55 (66 %) | w058, w057 | 144.5 | 76 % | 10 % |
| 58 | 56 (52 %) | w059 | 143.8 | 72 % | 16 % |
| 59 | 56 (54 %) | w059 | 152.0 | 89 % | 2 % |
| 60 | 57 (54 %) | none | 152.5 | 90 % | 3 % |
| 61 | 58 (52 %) | none | 149.7 | 86 % | 6 % |
| 62 | 59 (45 %) | none | 150.1 | 80 % | 8 % |
| 63 | 60 (44 %) | none | 148.2 | 77 % | 6 % |
| 64 | 61 (42 %) | none | 150.2 | 74 % | 11 % |
| 65 | 61 (55 %) | none | 147.1 | 78 % | 6 % |
| 66 | 62 (66 %) | none | 148.0 | 80 % | 6 % |
| 67 | 63 (73 %) | none | 148.9 | 76 % | 8 % |
| 68 | 64 (71 %) | none | 146.0 | 76 % | 9 % |
| 69 | 65 (66 %) | none | 146.4 | 76 % | 9 % |
| 70 | 66 (59 %) | none | 145.3 | 81 % | 6 % |
| 71 | 67 (51 %) | none | 143.1 | 78 % | 5 % |
| 72 | 67 (48 %) | none | 144.4 | 78 % | 6 % |
| 73 | 68 (49 %) | none | 140.1 | 75 % | 7 % |
| 74 | 69 (60 %) | none | 141.3 | 78 % | 8 % |
| 75 | 70 (62 %) | none | 141.3 | 76 % | 10 % |
| 76 | 71 (55 %) | none | 138.1 | 73 % | 11 % |
| 77 | 71 (54 %) | none | 138.4 | 67 % | 16 % |
| 78 | 72 (69 %) | none | 135.6 | 73 % | 10 % |
| 79 | 73 (68 %) | none | 138.2 | 70 % | 14 % |
| 80 | 74 (60 %) | none | 139.4 | 82 % | 6 % |
| 81 | 75 (53 %) | none | 138.0 | 77 % | 11 % |
| 82 | 75 (50 %) | none | 138.1 | 74 % | 11 % |
| 83 | 76 (52 %) | none | 135.6 | 69 % | 13 % |
| 84 | 77 (44 %) | none | 135.3 | 71 % | 12 % |
| 85 | 78 (41 %) | none | 138.0 | 79 % | 8 % |
| 86 | 79 (40 %) | none | 134.0 | 79 % | 8 % |
| 87 | 79 (43 %) | none | 133.5 | 78 % | 8 % |
| 88 | 80 (44 %) | none | 131.9 | 76 % | 9 % |
| 89 | 81 (47 %) | none | 133.1 | 78 % | 10 % |
| 90 | 82 (50 %) | none | 135.2 | 85 % | 4 % |
| 91 | 83 (51 %) | none | 134.8 | 80 % | 10 % |
| 92 | 84 (53 %) | none | 131.2 | 84 % | 5 % |
| 93 | 85 (48 %) | none | 128.2 | 79 % | 8 % |
| 94 | 86 (49 %) | none | 126.6 | 73 % | 13 % |
| 95 | 87 (53 %) | none | 125.0 | 80 % | 6 % |
| 96 | 88 (57 %) | none | 121.9 | 74 % | 12 % |
| 97 | 89 (53 %) | none | 115.0 | 82 % | 5 % |
| 98 | 90 (48 %) | none | 108.5 | 77 % | 8 % |
| 99 | 91 (45 %) | none | 100.6 | 77 % | 8 % |
| 100 | 92 (43 %) | none | 96.8 | 76 % | 10 % |
| 101 | 93 (42 %) | none | 90.9 | 78 % | 8 % |
| 102 | 94 (32 %) | none | 87.0 | 70 % | 14 % |
| 103 | 94 (40 %) | none | 81.8 | 80 % | 6 % |
| 104 | 95 (43 %) | none | 77.7 | 75 % | 10 % |
| 105 | 96 (43 %) | none | 72.7 | 69 % | 15 % |
| 106 | 97 (41 %) | none | 70.2 | 77 % | 7 % |
| 107 | 97 (30 %) | none | 65.3 | 69 % | 15 % |
| 108 | 98 (39 %) | none | 61.7 | 73 % | 11 % |
| 109 | 99 (46 %) | none | 58.3 | 80 % | 6 % |
| 110 | 100 (54 %) | none | 50.5 | 81 % | 6 % |
| 111 | 101 (57 %) | none | 42.9 | 76 % | 10 % |
| 112 | 102 (59 %) | none | 37.1 | 82 % | 4 % |
| 113 | 103 (57 %) | none | 34.3 | 82 % | 5 % |
| 114 | 104 (52 %) | none | 32.2 | 80 % | 7 % |
| 115 | 105 (50 %) | none | 29.6 | 85 % | 3 % |
| 116 | 106 (53 %) | none | 24.5 | 84 % | 5 % |
| 117 | 107 (47 %) | none | 16.5 | 82 % | 6 % |
| 118 | 107 (39 %) | none | 2.0 | 79 % | 2 % |

</details>

## Changes

- **29 December 2026, version 1.2.** New ink on every turn and second layer (three models, one of them on the 2.4 um scan), a strip without wedges, the columns as pages, `columns.csv` and `ink_dark_fields.csv`. The README got short, its long text stands here. Meshes, turn numbers and marks are the same.
- **26 December 2026, a third search.** Two programs searched the same 20 windows. I expect about 55 jumps and cut folds there now, not 30. `by_lot_search.csv` is new. The meshes are the same.
- **26 December 2026.** The 20 windows drawn by lot were gone through a second time. The table has what both looks found together, 43 places before the cut and 28 after it, where it
  said 45 and 31. `by_lot.csv` is new, and the text names the centre line as the one thing set by hand. The meshes are the same.
- **25 December 2026, version 1.1.** All sheets counted again, 118 turns in place of 108, new turn numbers, jumps cut out, bridges over holes with marks, ink
  read again on every turn in the new reconstruction, new masks of the doubtful places. Version 1.0 stays in the [releases](https://github.com/AndreasHad04/pherc139-unrolled/releases).
- **24 December 2026.** Masks of the doubtful places, pictures and ink maps of 22 turns put back on their meshes.
- **23 December 2026, version 1.0.**

## Licence and credits

Scripts: MIT. Meshes, ink maps and pictures: CC BY-NC 4.0, because they come from the scans of the Vesuvius Challenge.
Scan, centre line, hand traced fibres and published wraps: Vesuvius Challenge and EduceLab. Winding surface model v3: Sean Johnson
and the Vesuvius Challenge team. Ink models: ink_canonical_2um by the Vesuvius Challenge team, Reader V3, and KALAMOS S, which started from Studio by Priyank Aranke. Fibre test: Abd Elilah Tauil. The page uses OpenSeadragon.

This work was supported by computing time awarded on the Aphroditi infrastructure of the High Performance Computing and AI Facility of The Cyprus Institute under project ID 423. Computational resources were provided by the High Performance Computing facility of the University of Cyprus (UCY HPC), https://hpc.ucy.ac.cy.
