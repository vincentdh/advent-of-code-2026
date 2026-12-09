#!/usr/bin/env python3

import argparse
import math
import sys


parser = argparse.ArgumentParser(
    prog="decryptor.py",
    description="Advent of code 2026 - day 8 - Part 1 & 2",
)

def getArguments():
    parser.add_argument(
        "-t", "--test", action="store_true", help="Use test input instead of real input"
    )
    parser.add_argument("-s", "--seed", type=str, default=None, help="Small string of letters that act as the starting point for the string extension algorithm")
    parser.add_argument("-i", "--index", type=int, default=0, help="Password start position (1-based index)")
    parser.add_argument("-l", "--length", type=int, default=0, help="Length of the password")
    parser.add_argument("-2", "--part2", action="store_true", help="Add 100 000 000 000 000 to the password start position. (A.k.a Part 2)")
    args = parser.parse_args()
    return args

def findCharAt(seed: str, position: int) -> str:
    seedLength = len(seed)
    p = position
    while p >= seedLength:
        k = (1 + math.isqrt(8*(p+1-seedLength) - 7)) // 2
        o = p - (seedLength + (k-1)*k//2)
        p = 2*k - 2 - o
    return seed[p]

def main():
    args = getArguments()
    if args.test:
        passwordIndex = 60
        passwordLength = 8
        seed = "abcde"
    else:
        passwordIndex = args.index
        passwordLength = args.length
        seed = args.seed
        if seed is None or passwordLength <= 0 or passwordIndex < 0:
            print("Error: Need to provide seed, password length and password index when not using test mode")
            sys.exit(1)
    if args.part2:
        passwordIndex += 100000000000000
                        
    password = ""
    for i in range(0, passwordLength):
        password += findCharAt(seed, passwordIndex + i - 1)
    print(f"Password is: {password}")
if __name__ == "__main__":
    sys.exit(main())
