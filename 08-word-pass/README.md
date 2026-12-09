# Day 8: Word Pass

Full text: [https://adventofcode.com/2026/day/8](https://adventofcode.com/2026/day/8)

Both parts can be solved by generating the string, then extracting the substring. 
Complexity stays O(n), no big deal...

...

...

Ho! I forgot... for part 2, you just need ~100TB of RAM and some spare time.

Jokes aside, I just left the algorithm for part 2.

First, we assign the length of the seed to the variable `seedLength` and initialize
`p` to the desired position within the long string. Next, we calculate `k`, which 
corresponds to the round number that generated the sequence containing `p`, and `o`, the
offset of `p` in the sequence. Once done, we recalculate `p` to get the new position and
loop those calculations until `p` is smaller than the seed length. Finally, we can
return the character at the `p` position in the seed.

Do that in a loop, incrementing `p` each time for the number of characters you need, and you have a password!

To run the script, you can either use `-t` to load the AoC example, or specify the seed, 
index and length. Use `-2` to automaticaly add the `100000000000000` to the index.

```shell
usage: decryptor.py [-h] [-t] [-s SEED] [-i INDEX] [-l LENGTH] [-2]

Advent of code 2026 - day 8 - Part 1 & 2

options:
  -h, --help           show this help message and exit
  -t, --test           Use test input instead of real input
  -s, --seed SEED      Small string of letters that act as the starting point for the string extension algorithm
  -i, --index INDEX    Password start position (1-based index)
  -l, --length LENGTH  Length of the password
  -2, --part2          Add 100 000 000 000 000 to the password start position. (A.k.a Part 2)
```