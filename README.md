# brineg

Clock page CLK2612250500A, published 2026-12-25 05:00 UTC.

brineg is one small Python file that works out the grams of salt for a brine. It needs Python 3 and nothing else.

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 brineg.py 250 2
5.1 grams of salt
$ python3 brineg.py 250 3
7.7 grams of salt
$ python3 brineg.py 250 5
13.2 grams of salt
$ python3 brineg.py 250 6
16.0 grams of salt
$ python3 brineg.py 250 8
21.7 grams of salt
$ python3 brineg.py 500 2
10.2 grams of salt
$ python3 brineg.py 500 3
15.5 grams of salt
$ python3 brineg.py 500 5
26.3 grams of salt
$ python3 brineg.py 500 6
31.9 grams of salt
$ python3 brineg.py 500 8
43.5 grams of salt
$ python3 brineg.py 1000 2
20.4 grams of salt
$ python3 brineg.py 1000 3
30.9 grams of salt
$ python3 brineg.py 1000 5
52.6 grams of salt
$ python3 brineg.py 1000 6
63.8 grams of salt
$ python3 brineg.py 1000 8
87.0 grams of salt
$ python3 brineg.py 2000 2
40.8 grams of salt
$ python3 brineg.py 2000 3
61.9 grams of salt
$ python3 brineg.py 2000 5
105.3 grams of salt
$ python3 brineg.py 2000 6
127.7 grams of salt
$ python3 brineg.py 2000 8
173.9 grams of salt
$ python3 brineg.py 3000 2
61.2 grams of salt
$ python3 brineg.py 3000 3
92.8 grams of salt
$ python3 brineg.py 3000 5
157.9 grams of salt
$ python3 brineg.py 3000 6
191.5 grams of salt
$ python3 brineg.py 3000 8
260.9 grams of salt
$ python3 brineg.py 5000 2
102.0 grams of salt
$ python3 brineg.py 5000 3
154.6 grams of salt
$ python3 brineg.py 5000 5
263.2 grams of salt
$ python3 brineg.py 5000 6
319.1 grams of salt
$ python3 brineg.py 5000 8
434.8 grams of salt
```

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Examples

Every row below was printed by the script itself.

| water_ml | percent | result |
|---|---|---|
| 250 | 2 | 5.1 grams of salt |
| 250 | 3 | 7.7 grams of salt |
| 250 | 5 | 13.2 grams of salt |
| 250 | 6 | 16.0 grams of salt |
| 250 | 8 | 21.7 grams of salt |
| 500 | 2 | 10.2 grams of salt |
| 500 | 3 | 15.5 grams of salt |
| 500 | 5 | 26.3 grams of salt |
| 500 | 6 | 31.9 grams of salt |
| 500 | 8 | 43.5 grams of salt |
| 1000 | 2 | 20.4 grams of salt |
| 1000 | 3 | 30.9 grams of salt |
| 1000 | 5 | 52.6 grams of salt |
| 1000 | 6 | 63.8 grams of salt |
| 1000 | 8 | 87.0 grams of salt |
| 2000 | 2 | 40.8 grams of salt |
| 2000 | 3 | 61.9 grams of salt |
| 2000 | 5 | 105.3 grams of salt |
| 2000 | 6 | 127.7 grams of salt |
| 2000 | 8 | 173.9 grams of salt |
| 3000 | 2 | 61.2 grams of salt |
| 3000 | 3 | 92.8 grams of salt |
| 3000 | 5 | 157.9 grams of salt |
| 3000 | 6 | 191.5 grams of salt |
| 3000 | 8 | 260.9 grams of salt |
| 5000 | 2 | 102.0 grams of salt |
| 5000 | 3 | 154.6 grams of salt |
| 5000 | 5 | 263.2 grams of salt |
| 5000 | 6 | 319.1 grams of salt |
| 5000 | 8 | 434.8 grams of salt |

## From Python

```python
>>> from brineg import calc
>>> calc(1000, 5)
'52.6'
```

## Source

```python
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
```
## Run it

```sh
python3 brineg.py 1000 5
```

Output:

```
52.6 grams of salt
```

The arguments, in order, are water_ml, percent. All of them are plain numbers.

## About the numbers

The percentage is salt by weight of the finished brine. Weigh the salt, since a spoon of coarse salt holds less than a spoon of fine.

