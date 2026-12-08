#!/usr/bin/env python3
import os
import math

from pathlib import Path
TEST: bool = True

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day08{"_test" if TEST else ""}_input.dat"

LINES  = (CURR_PATH / FILE_NAME).read_text().splitlines()
seed = LINES[0].split(": ")[-1]
start = int(LINES[1].split(": ")[-1]) + 100000000000000
length = int(LINES[2].split(": ")[-1])

print("Input:")
print("\n".join(LINES) + "\n")


print(f"Generating password using seed {seed}, start of password at {start} with a length of {length}\n")

l = [c for c in seed]
i = 0

while len(l) < start + length:
    l.extend(reversed(l[i:2*i+1]))
    i+=1

print("".join(l[start-1:start-1+length]))

l = [c for c in seed]
i = 0

has_pattern = False

def correct_len(l, n):
    for i in range(n):
        v = l[i]
        j = i + n
        while j < len(l):
            if 

# The algorithm:
# There probably will be a pattern (I hope :-))
# The first len are a unique combo, so pattern needs to be > initial len
# also: We want to see the pattern at least 3 times repeating in the string, and
# then increment and see it in three cycles.
# If there if we reach n = len / 3 and no pattern found: increment and continue from len/3 onwards
# untill the next len / 3.


"""
abcabcab
01234567

pl = 3

l[0] == l[3] == l[6]
l[1] == l[4] == l[7]
l[2] == l[5] -> l[8] oob
"""

def get_pattern_len(chars):
    pattern_len = 1
    while pattern_len < math.floor(len(chars)/2):
        if correct_len(l, pattern_len):
            return pattern_len
        pattern_len += 1
    return -1



has_pattern = False
n_cycles = 0
pl = -1
while n_cycles < 3:
    l.extend(reversed(l[i:2*i+1]))
    i+=1
    npl = get_pattern_len(l)
    if npl != -1 and npl == pl:
        n_cycles+=1
    pl = npl

