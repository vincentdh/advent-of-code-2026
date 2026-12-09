# Day 2: Fulminating Farmland

Full text: [https://adventofcode.com/2026/day/2](https://adventofcode.com/2026/day/2)

In part 1, I replaced the letter with a value to compute the travel distance.

For part 2, I rearranged the program by executing a first sort, then extracting all the `'0'`, and then a reverse sort on the remaining values.

## How to run it

```shell
# Run tests
$> bun test

# Run part 1
$> bun run part1 --program obbvb
# Travel distance: 16

# Run part 2
$> bun run part2.ts --program obbvb

# Original Program:		obbvb
# Rearranged Program:		vbbbo
# Travel distance: 25
```