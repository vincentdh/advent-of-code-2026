# Day 2: Fulminating Farmland

Full text: [https://adventofcode.com/2026/day/2](https://adventofcode.com/2026/day/2)

## How to run it

```shell
# Run tests
$> bun test

# Run the part 1
$> bun run part1 --program

# Compile into binary
$> bun run compile

# Run part 1 from binary
$> ./dist/dusty-shed --list input.txt
# Run part 2 from binary
$> ./dist/dusty-shed --list input.txt --part2
```

## Devlog

### [2026-12-02 15:20] Starting late today

Today's puzzle is about looping a repetitive pattern to find how many steps are needed to complete a given sequence...

I'll stick to bun today, but maybe I should try other languages in the next days...

### [2026-12-02 15:20] AI is everywhere

I just realized that `bun init` automagically creates a `CLAUDE.md`... I promise I didn't use Claude yesterday! This time, I'm deleting it!

### [2026-12-02 15:54] Part 1 done

Replace, loop, cast, check, accumulate and done!

Let's see part 2...

### [2026-12-02 16:35] Bip! boup! Beep beep beep! Done :)

Once rearranged, it was possible to keep the same computation for the travel distance.

However, the way I did the computation made the rearrangement a bit trickier. I had to sort once first, find the index of the next waypoint, slice the array, reverse sort the remaining waypoints and append them.

That's it! :)

See you tomorrow!