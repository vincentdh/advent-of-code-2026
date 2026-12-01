# Day 1: Dusty Shed

Full text: [https://adventofcode.com/2026/day/1](https://adventofcode.com/2026/day/1)

## My Journal

### 2026-12-01 09:22 - First thought

First year, first puzzle. Before even reading the problem, my first thought is
to go with TypeScript and run it with bun. As this is my first entry, I'll go
with something I'm really comfortable with. Might not be the most original solution,
but I don't know the full extent yet.

Let's read the story now...

### 2026-12-01 09:33 - Ain't that bad...

A list of 1987 ids and need to find the 3 most common ids...

Let's read the list with `Bun.file()`, sort it, and add them to a map. If it
does not exists in the map, I add it with the value 1, other wise, just increment
the value. Once the map is completed, turn the map in a array and sort by occurence.
