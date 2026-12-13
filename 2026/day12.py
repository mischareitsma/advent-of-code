#!/usr/bin/env python3
import os

from pathlib import Path
TEST: bool = True

CURR_PATH: Path = Path(os.path.basename(__file__)).parent
FILE_NAME = f"day11{"_test" if TEST else ""}_input.dat"

# Implement A*, then have the up/down/left/right be "weighted" by the
# number of steps it takes.
``
