"""01 · Where does an answer begin?"""
import json
import math
from statistics import mean


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def sigmoid(x):
    return 1/(1+math.exp(-x))


def lab01(rng):
    """Causal prefix averages and the first reply probability."""
    tokens = [[1, 0], [0, 2], [1, 0]]
    h = []
    for t, token in enumerate(tokens):
        # TODO average · See README.md for the exercise.
        average = todo("average")
        h.append(add(token, average))
    return dict(hidden=h, yes=[sigmoid(x-y) for x, y in h])


if __name__ == "__main__":
    result = lab01(None)
    print(json.dumps(result, indent=2, allow_nan=False))
