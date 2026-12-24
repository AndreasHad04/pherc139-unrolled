# PHerc. 139: a first automatic unrolling, 108 turns with ink

**This is a first pass, not a finished scroll.** About a quarter of the papyrus is on none of the turns, and in places a turn jumps
onto the neighbouring sheet, most of all where sheets are pressed together. [How far to trust it](#how-far-to-trust-it) has the
numbers and the jumps we know of. Look at the spot in the scan before you build on it.

**[Open the scroll in your browser](https://andreashad04.github.io/pherc139/)** (nothing to install, works on a phone)

https://github.com/user-attachments/assets/e1001d80-6dc7-4250-9b6b-047388606ccc

*From the closed scroll to the text in 66 seconds. Watch it in [full quality](https://andreashad04.github.io/pherc139/film/) or
download it [in 4K](https://github.com/AndreasHad04/pherc139-unrolled/releases/download/v1.0/pherc139_film_4k.mp4). The scroll,
the papyrus and the ink are the data of this release, only the light, the colours and the table are added.*

[![Six neighbouring turns, 59 cm of papyrus](figures/turns_62_to_57.jpg)](https://andreashad04.github.io/pherc139/)

*Six of the 108 turns side by side: 59 cm of papyrus over the full height of the scroll. The dark strokes are the output of the
public Studio ink model.*

PHerc. 139 is a carbonised scroll that is still rolled up. This repository has about three quarters of its papyrus as flat meshes,
turn by turn: 9,564 cm2 over the whole height of the scroll (17.9 cm, planes 1,405 to 20,512 of the 9.362 um scan), a strip of
8.25 m from the outermost turn to the core. No wrap of this scroll was traced, no seed was set and no point was marked by hand.

## What you can do with it

- **Roll it open yourself.** On [this page](https://andreashad04.github.io/pherc139/unroll/) a slider opens the closed scroll, turn by
  turn. Look at it from any side, click the open part and go from there to the letters.
- **Look around.** The [page](https://andreashad04.github.io/pherc139/) goes from the whole strip down to single letters. Turn
  the ink on and off, see in blue what the published wraps cover, click a letter to get its place in the scan and a link to
  that exact view, or type a scan coordinate and land on the sheet there.
- **Open a turn in VC3D**, or in any tool that takes a published segment. Every folder in `turns/` is a plain tifxyz on volume
  20250728140407.
- **Run your own ink model on it.** In InkTab, for example, paste
  `https://github.com/AndreasHad04/pherc139-unrolled/tree/main/turns/PHerc0139_t044` as the link of the sheet.
- **Find out where your own segment lies.** `python locate.py turns my_segment` lists the turns it lies on, so you see if it
  changes sheet on the way. `python locate.py turns 5200 3000 2600` does the same for one point.
- **Check a trace, a cutter or a stitcher.** `python locate.py turns my_segment --csv numbers.csv` writes a winding number for
  every node. It has a fraction and runs on over the seam between two turns (43.98, 44.00, 44.02), so two pieces of one sheet
  fit together and two sheets on top of each other differ by one. The table also has the distance to that turn and to the next
  one. Neighbouring turns are 127 um apart (median), and over all 37 published wraps a node lies 22 um (median) from the turn it is
  on. A node is safe when its turn is within about 45 um and the next one at least twice as far. That is 83 % of all nodes, from
  64 % in w035 to 94 % in w023. For the rest look at the scan.
- **Look up a published wrap.** `published_wraps.csv` lists the turns each of the 37 published wraps lies on, how many sheets it
  is from the next wrap, and the gap between the two meshes, which is measured without these numbers.
- **Ask for more.** If you need a turn as a finer mesh or as a flattened surface volume, open an issue with its number and I
  will add it.

The meshes alone are in the [release](https://github.com/AndreasHad04/pherc139-unrolled/releases/latest) as one zip.

## The sheet before w047

Several people found that the published wraps repeat a sheet at w045 and w046 and leave out the real one before w047: nerln in
[villa #1547](https://github.com/ScrollPrize/villa/issues/1547), EconLearn in
[#3060](https://github.com/ScrollPrize/villa/issues/3060), mrluker in
[#3076](https://github.com/ScrollPrize/villa/issues/3076). andreaenea0, Interleaf and rotem4997 traced or read parts of it.

Here it comes out by itself. w045 and w046 lie mostly on the same two turns, 42 and 43, and w047 on 44 and 45. The sheet in
between is the end of turn 43 and the start of turn 44, and it is there from the first plane to the last. Turn 44 has 116.0 cm2.
At the heights the published wraps reach it has 51.4 cm2, and 33.8 cm2 of that have no published wrap.

![Cross section at the missing sheet](figures/sheet_before_w047.jpg)

*Plane 5,200. The published wraps w045 and w046 run on one sheet, the next sheet has no wrap, then comes w047. The turns of this
release go through every sheet once.*

ElaiWK found, and milkem223 checked, three places where the trace of w045 and w046 leaves its sheet, crosses a gap and goes on
along another one ([villa #3076](https://github.com/ScrollPrize/villa/issues/3076)). In all three it goes from turn 42 to turn
43, the next sheet outwards. Both sheets run on without a break:

![Three places where the published trace changes sheet](figures/w046_changes_sheet.jpg)

*Sections along the published trace of w046 (red), turn 42 laid flat. A and B are the points from the issue.*

A second place like it: w041 and w042 lie on one sheet over more than half of their surface.

One open question: between w033 and w037 the published wraps count two sheets more than this unrolling does. On plane 5,000 the
scan shows one sheet for every line here, but w034 and w035 lie 91 um apart (median) where these numbers call 65 % of them one
sheet. If you want to find a mistake, look there first.

## Next to the 37 published wraps

The same planes, the same measures, both sets filled in to the same grid.

| | this unrolling | published wraps w023 to w059 |
|---|---|---|
| surface that repeats another sheet of its own set (within 28 um) | 1.0 % | 18.5 % |
| surface within 19 um of papyrus | 93.8 % | 88.6 % |
| surface exactly on papyrus | 74.6 % | 62.6 % |
| papyrus of the scroll that has a sheet within 75 um | 75.6 % (81.1 % with the second layers) | 10.4 % |
| area in the planes of the published wraps | 3,594 cm2 | 1,535 cm2 |
| area in all | 9,564 cm2 | 1,535 cm2 |

The wraps were made by hand for a part of the scroll, so the area rows only say how much more there is now. The first row and the
area rows can be repeated from the meshes alone:

```
pip install numpy scipy tifffile opencv-python
python get_wraps.py wraps
python compare_wraps.py turns wraps out.json
```

![Cross section of the whole scroll](figures/cross_section.jpg)

*Plane 8,000: the scan, and the same plane with all turns, one colour a turn.*

## How it works

1. **Winding phase.** The public winding surface model v3 runs on the whole masked scan in 192 voxel tiles every 96 voxels. In
   every tile its phase is a whole number on each sheet, but each tile starts counting anywhere.
2. **One number for every sheet.** Every tile gets one unknown whole number for each block of 32 voxels. Wherever two blocks of
   a tile or two overlapping tiles meet, they vote for the step between them. All steps of the whole scroll are solved
   together: robust least squares for the start, then minimum cuts over the whole graph that move sets of blocks by one until no
   move lowers the weight of the broken votes. At the end 98.4 % of the votes hold. The phase plus this number is one field
   over the scroll that grows by one from turn to turn.
3. **Sheets as level sets.** The sheets are the places where the field passes a whole number. No surface is grown, so no surface
   can drift onto its neighbour. The points get a second solve of the same kind with links along and across the sheets. Its one
   rule comes from the papyrus: going outward the number may skip where sheets are pressed together, it may never fall back.
4. **Laying flat.** The points of one turn are linked to their neighbours on the same layer and laid into the plane as rigidly as
   possible, links that do not fit lose their weight. Where two layers carry one number (folds, crushed places) the smaller one
   goes into `second_layers`. Every place that is stretched more than 1.5 times, which is what a step onto the next sheet looks
   like, is cut out. Those cuts are the thin gaps in the pictures.
5. **Ink.** The Studio model as released (512 px windows at half overlap, Hann blend) reads the 31 layers around every turn once.

What goes in besides the scan: the winding model, the ink model and the centre line of the scroll that the Vesuvius Challenge
publishes. On one 96 GB card the winding model takes about 8 hours for the whole scroll, numbers and flat sheets about 2 and the
ink about 4. The code follows under MIT in January.

## How far to trust it

- **Sheet numbers.** Nobody has annotated this scroll by hand, but Paris 4 has such annotations. The same steps on nearly all of
  Paris 4, checked against the hand annotations of the organisers' spiral dataset, put 96.3 % of the points marked as one sheet
  on one number and get 94.8 % of the counted steps between sheets right. So expect a turn to change sheet in places, most of
  all where sheets are crushed together.
- **Jumps we know of.** Rotem Ash looked at turns 33 and 34 and found places where one number changes sheet. We followed the sheets
  through the scan there. Around z y x 5374 3491 4331 and 6088 3865 1891 turn 33 and a second layer of the same number trade places.
  Around 5426 3199 4295 and 4138 3473 1967 a loose sheet carries number 34 on one side and 33 on the other. Around 4099 3449 1934
  turn 34 crosses a gap. Nobody has gone through the other turns like this yet, so there are more. If you find one, open an issue
  with the place. The next version mends them.
- **Doubtful places.** `doubtful/` has a mask for every turn on the grid of its mesh (255 doubtful, 90 papyrus, 0 nothing), the page
  shows them in orange. A place is marked when over a fifth of the short walks that follow the papyrus through the scan there end on
  a sheet with another number, or when the numbers of the sheets around it contradict it. That is 21 % of the area. Along the
  published wraps 12 jumps can be checked, the marks find 10 of them. Most marked places are right all the same, they are the ones to
  look at first. For labelling letters turns 24, 40 and 56 are a good start: rows of writing in the upper half and few marks
  (8, 15 and 12 % of the turn). `doubtful.csv` has the share for every turn.
- **What is missing.** About a quarter of the papyrus is on none of the turns (measured on 12 planes, papyrus is every
  voxel above the Otsu level of the scan). About 540 cm2 were cut out as stretched or too small. The first three turns are small pieces, and the
  outer turns have wide gaps.
- **Ink.** The ink is what a model sees. It is not a reading, it also marks some fibres and cracks, and no papyrologist has
  looked at it. Labelled pieces of this scroll were part of the training of the Studio model, so it does better here than on a
  scroll it never saw.
- **Numbers.** Turn 1 is the innermost turn, turn 108 the outermost. They are not the numbers of the published wraps.
  `turns.csv` lists which wraps lie on which turn.

## Files

| path | content |
|---|---|
| `turns/PHerc0139_t001` to `t108` | one tifxyz a turn, a node every 16 voxels, coordinates in the 9.362 um volume 20250728140407 |
| `second_layers/` | 153 smaller pieces (745 cm2) where a second layer carries the number of a turn |
| `pictures/` | every turn as one picture, papyrus with the ink over it, 37 um a pixel |
| `ink/` | the ink map alone, same size. Row r, column c of the mesh is pixel (4c, 4r) in both |
| `turns.csv` | area, height and the published wraps on every turn |
| `doubtful/`, `doubtful.csv` | where a turn may sit on the wrong sheet, a mask a turn and its share |
| `published_wraps.csv` | the 37 published wraps: turns, winding numbers from and to, distance to the turn, sheets and gap to the next wrap |
| `locate.py`, `centre.csv` | which turns a point or a segment lies on, the centre line of the scroll it uses for the winding number |
| `get_wraps.py`, `compare_wraps.py` | the comparison above |

Straight interpolation between the nodes stays within 0.6 voxels of the full mesh for 95 % of the surface.

## Changes

- **24 December 2026, evening.** Masks of the doubtful places for all 108 turns, also as a switch on the page. The meshes are unchanged.
- **24 December 2026.** On turn 1, turn 87 and turns 89 to 108 the pictures, the ink maps and the strip in the browser lay beside
  their meshes, by 1 mm to 2 cm, so a click there gave the wrong place in the scan. The meshes were right and are unchanged. If you
  took a picture or an ink map of one of these turns before, please take it again. Every picture has now been compared with the
  scan read at the nodes of its mesh, and all 108 fit.

## Licence and credits

Scripts: MIT. Meshes, ink maps and pictures: CC BY-NC 4.0, because they come from the scans of the Vesuvius Challenge.
Scan, centre line and published wraps: Vesuvius Challenge and EduceLab. Winding surface model v3: Sean Johnson and the Vesuvius
Challenge team. Studio ink model: Priyank Aranke. The page uses OpenSeadragon.
