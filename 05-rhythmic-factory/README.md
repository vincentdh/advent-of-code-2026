# Day 5: Rythmic Factory

Full text: [https://adventofcode.com/2026/day/5](https://adventofcode.com/2026/day/5)

I decided to switch to Python. I really like TypeScript and I'm really comfortable with
it, but sometimes it's nice to work with other things!

For the first part, I opted for simplicity: generate all possibilities, evaluate them, 
store the results in a set (which eliminates duplicates), and then use the `sum()` 
method on that set.

For part 2, I used a worklist algorithm to keep track of different values reached
without building a set of sequences.

> [!NOTE]
> The input present in the scripts is the example given on the AoC day 5 page.
> You must edit the script to run it with your input.