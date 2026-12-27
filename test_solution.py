from solution import solve

assert solve([3, 1], [2, 4], 5) == [(1, 4), (3, 2)]
assert solve([1], [2, 2], 3) == [(1, 2), (1, 2)]
assert solve([1], [2], 10) == []
print("All three checks passed.")
