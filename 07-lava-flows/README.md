# Day 7: Lava Flows

Full text: [https://adventofcode.com/2026/day/7](https://adventofcode.com/2026/day/7)

An other graph, an other Python day! I see the instructions as a dependency graph (DAG).
When a node is relative to other nodes ("between" or "from"), those nodes needs to 
be resolve first.
i.g. "C is between A and B" -> C is dependent of A and B.

For part 1, I implemented a recursive DFS with memoization that resolves
only the needed nodes, avoids unnecessary re-computation, and detects cycles.

For part 2, I quickly noticed that some nodes referenced each other. Since the graph
turned out not to be a directed acyclic graph, I had to find a new method to resolve
the nodes, as a recursive depth-first search (DFS) cannot resolve nodes when circular
dependencies are present. So, I converted the definitions into linear equations and 
solved them using the Gauss-Jordan method.

> [!TIP]
> The example from AoC can be used simply by adding the flag `--test` or `-t`.
> You can search for other nodes with part2.py using the flag `--node` followed
> by the node ID.
