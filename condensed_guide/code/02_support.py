from itertools import combinations
import numpy as np

baskets = list(map(set, ["ABC", "AB", "AC", "BC", "ABC"]))
items = sorted(set().union(*baskets))
counts = {}
for size in range(1, len(items) + 1):
    for candidate in combinations(items, size):
        counts[candidate] = sum(set(candidate) <= t for t in baskets)
n = len(baskets)
s_a = counts[("A",)] / n
s_b = counts[("B",)] / n
s_ab = counts[("A", "B")] / n
confidence = s_ab / s_a
lift = confidence / s_b
assert np.isclose(lift, 0.9375)
