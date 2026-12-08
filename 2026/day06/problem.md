# 2026 day 6

https://adventofcode.com/2026/day/6

## --- Day 6: Obscured Airfield ---

Visibility from the storms is so bad that you don't even notice the towering [control tower](https://en.wikipedia.org/wiki/Air_traffic_control#Airport_traffic_control_tower) until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of *pixie dust* is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a *large, square grid of lights*; each light is connected to the orthogonally (not diagonally) adjacent lights by *wires*.

There's just one problem: the lighting system is currently *all tangled up*, and the Elves are having trouble untangling it. Fortunately, it comes with an *instruction manual* (your puzzle input) which describes *which lights are connected* to which other lights.

For example, suppose you had the following instruction manual:

```
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3

```

Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line `7-8` means "light `7` is connected to light `8`", while the line `5-7,6,2` means "light `5` is connected to light `7`, light `6`, and light `2`" (but says nothing about whether lights `7`, `6`, or `2` are connected with each other). Connections aren't directional; `1-2` means the same thing as `2-1`.

Visually, the above example unfolds into the following shape:

```
4--9--2
|  |  |
1--*6*--5
|  |  |
3--8--7

```

To begin, the Elves would like to know the ID of the light which is *exactly in the middle of the grid*. In the above example, the ID of the light in the middle of the grid is `*6*`.

Analyze the wire connections described in the instruction manual. *What is the ID of the light which is exactly in the middle of the grid?*

## Summary (simple)

**Input:** Many lines. Each line looks like `5-7,6,2`.

- The number before `-` is one light.
- The numbers after `-` are other lights connected to it by wire.
- If light `5` connects to `7`, that is the same as `7` connecting to `5`.
- When you build the full map from all lines, the wires form one square grid (like graph paper).
- In that grid, each wire joins two lights that touch up, down, left, or right. No diagonal wires.

**Goal:** Find the light in the exact center of that square grid. Report its ID number.

The grid has an odd side length (3×3, 5×5, …). So one light is the middle.

**Example lines**

```
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```

Those wires fold into this 3×3 square (read left to right, top row first):

```
4  9  2
1  6  5
3  8  7
```

Middle light: **6**. That is the answer for this example.

**How to read a line:** Take the part before `-` as light A. Split the part after `-` on commas to get lights B, C, … Record that A connects to each of them (both ways).

## --- Part Two ---

Based on your analysis, the Elves start to untangle the giant grid of lights and wires. Directly connected lights are all the same distance apart, and the wires neatly form squares with lights at the corners. However, they quickly realize a new problem: they don't know the correct orientation for the grid!

Fortunately, the lighting system also comes with a method that can be used to set up the grid in exactly the correct orientation by putting the lights with IDs `1`, `2`, and `3` at specific [coordinates](https://en.wikipedia.org/wiki/Cartesian_coordinate_system):

- The light with ID `1` goes at coordinates `47,30`.

- The light with ID `2` goes at coordinates `29,59`.

- The light with ID `3` goes at coordinates `56,35`.

After flipping and rotating the grid appropriately to line up those lights at the necessary positions, the lighting system is correctly oriented.

In the above example, if you were to instead place the light with ID `1` at `11,20`, place the light with ID `2` at `10,22`, and place the light with ID `3` at `12,20`, then the light with ID `7` would end up at coordinates `*12,22*`. (This example uses much smaller coordinates for light IDs `1`, `2`, and `3` because it unfolds into a much smaller shape than your actual input. Your actual input should use the three coordinates in the list above.)

Once the lighting system is correctly positioned, *what are the coordinates of the light with ID `2026`?*

## Summary (simple) — Part Two

Input is the same wire lists as part one. They still form one square orthogonal grid. The grid may be rotated or flipped. You must place it on a plane.

Three anchor lights fix the pose on the real input. Light 1 goes at (47, 30). Light 2 goes at (29, 59). Light 3 goes at (56, 35). Coordinates are x,y. Adjacent lights on a wire stay one unit apart in the plane.

Find the rigid map from grid cells to coordinates that hits those three anchors. Report x,y for light ID 2026.

Toy example (small anchors, same 3×3 shape as part one): put light 1 at (11, 20), light 2 at (10, 22), light 3 at (12, 20). Then light 7 lands at (12, 22). Use the big anchor triple on your real input, not the toy numbers.
