#!/usr/bin/env python3
"""brineg: grams of salt for a brine."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: water_ml, percent."""
    return round(a*b/(100-b),1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: brineg.py water_ml percent")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "grams of salt")
