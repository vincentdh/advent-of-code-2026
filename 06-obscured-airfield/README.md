# Day 6: Obscured Airfield

Full text: [https://adventofcode.com/2026/day/6](https://adventofcode.com/2026/day/6)

I chose Python again today. One of its strengths is its wide range of data-manipulation
libraries, often included out of the box, and I think this graph problem is well
suited to Python!

To find the center of the grid, I implemented a BFS that computes the distance from a
node to every other node. The largest of those distances is the node's eccentricity,
and the center is the node with the smallest eccentricity (the graph center).

For part 2, each node gets abstract grid coordinates from its BFS distances to two adjacent
corners (the only nodes with degree 2), using Manhattan-distance trilateration. Using the three fixed nodes, 
I fit an affine transform (least squares with NumPy) that maps the abstract grid onto the real coordinates.
That transform gives the position of every node, including the one we're looking for.

In part 2, you can visualise the result using the flag `-g`.

> [!NOTE]
> You must rename `example-input.txt` to `input.txt` before running the scripts.

## Dependencies

- Part 1: None

- Part 2:
  - [matplotlib](https://github.com/matplotlib/matplotlib)
  - [networkx](https://github.com/networkx/networkx)
  - [numpy](https://github.com/numpy/numpy)
