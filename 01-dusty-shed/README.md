# Day 1: Dusty Shed

Full text: [https://adventofcode.com/2026/day/1](https://adventofcode.com/2026/day/1)

## How to run it

```shell
# Run tests
$> bun test

# Run the part 1
$> bun run part1
# Run the part 2
$> bun run part2

# Compile into binary
$> bun run compile

# Run part 1 from binary
$> ./dist/dusty-shed --list input.txt
# Run part 2 from binary
$> ./dist/dusty-shed --list input.txt --part2
```

## Devlog

### [2026-12-01 09:22] First thought

First year, first puzzle. Before even reading the problem, my first thought is to go with TypeScript and run it with bun. As this is my first entry, I'll go with something I'm really comfortable with. Might not be the most original solution, but I don't know the full extent yet.

Let's read the story now...

### [2026-12-01 09:33] Ain't that bad...

A list of 1987 ids and need to find the 3 most common ids...

Let's read the list with `Bun.file()`, sort it, and add them to a map. If it does not exists in the map, I add it with the value 1, other wise, just increment the value. Once the map is completed, turn the map in a array and sort by occurence.

### [2026-12-01 10:07] First try, first fail

Well, it didn't worked as I thougth... Seemed simple, so I *YOLO*ed it... Should have validated with the example FIRST.

Second try... let's break down the problem, build the tests and then try to do  the code!

### [2026-12-01 11:19] Unit tests and e2e test sucessfull

I've splitted everything, wrote tests, and I have the right result.

Running my script with the real id lsit gave me a new result and ... Success!

Collected a gold start! ... now part 2 ...

### [2026-12-01 11:25] Part 2

Part 2 is asking to identify the 3 least common ids... I'll rename my `reverse-id-occurence-sort` to `id-occurence-sort` and export `ascendent` and `descendent`. Let's re-write the tests first! ;)

### [2026-12-01 11:33] Done!

This time it went as planed!

Just add `part2` and you'll get the anwser!

```shell
#> bun index.ts input.txt part2
Answer is: 93999312
Merry christmas!
```
