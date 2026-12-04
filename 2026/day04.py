#!/usr/bin/env python3
# Advent of Code 2026 - Day 01
import os

from pathlib import Path
TEST: bool = True

CURR_PATH: Path = Path(os.path.basename(__file__))
FILE_NAME = f"day04{"_test" if TEST else ""}_input.dat"

BAR_CODES = tuple((CURR_PATH.parent / FILE_NAME).read_text().splitlines())

def is_valid_pattern(pattern_len, bar_code):
    BAR_CODE_LEN: int = len(bar_code)

    c = list(bar_code[:pattern_len])

    for i in range(pattern_len):
            ni = pattern_len + i
            while ni < BAR_CODE_LEN:
                # c[i] == c[next_idx]
                # if c[i] == '?' but c[ni] not -> c[i] = c[ni]
                # if c[i] != '?' but c[ni] == '?' -> still valid
                # if c[i] != c[ni] after this: not valid.
                if c[i] == '?' and bar_code[ni] != '?':
                     c[i] = bar_code[ni]

                if c[i] != bar_code[ni] and bar_code[ni] != '?':
                     return False
                ni += pattern_len

    return True


def get_shortest_pattern(bar_code):

    BAR_CODE_LEN = len(bar_code)
    pattern_len = 1
    while (pattern_len < BAR_CODE_LEN):
        if is_valid_pattern(pattern_len, bar_code):
            return pattern_len
        pattern_len+=1

    return BAR_CODE_LEN


def get_min_ops(bar_code: str):
    if len(bar_code.replace("?", "")) <= 1:
        return 1

    return get_shortest_pattern(bar_code)

for bc in BAR_CODES:
     print(f"{bc:>10}: {get_min_ops(bc)}")

print(sum(get_min_ops(bc) for bc in BAR_CODES))
get_min_ops("".join(BAR_CODES))

print(BAR_CODES)
print("".join(BAR_CODES))

# rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
# rrovbrgogryybvrorrovbrgogryybvrorrovbrgogryybvrorrovbrgogryybvrorrovbrgogryybvro
# Should result in rrovbrgogryybvro, len 16, no 31 :-(
