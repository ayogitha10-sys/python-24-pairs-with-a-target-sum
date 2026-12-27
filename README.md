# 24 · Pairs with a target sum

Find pairs from two lists that add to target. Keep repeated matches and order by the first value.

## Worked example

```python
solve([3, 1], [2, 4], 5)
```

The function returns `[(1, 4), (3, 2)]`.

Try 1 with both right-hand values. Only 4 makes 5. Then try 3 with both values. Only 2 makes 5. This direct approach checks every pair and suits small inputs.

## Walk through the code

[solution.py](solution.py) explains each step in a comment. The example at the bottom runs when you start the file.

```python
# Define a function called solve. Its inputs are left, right, target.
def solve(left, right, target):
    # Start with an empty list of answers.
    pairs = []
    # Visit the left values in increasing order.
    for x in sorted(left):
        # Try every right value with this x.
        for y in right:
            # Check whether their sum matches the target.
            if x + y == target:
                # Save both numbers together as a pair.
                pairs.append((x, y))
    # Return all matches, including repeated pairs.
    return pairs


# Run the example only when this file is executed directly.
if __name__ == "__main__":
    # Show the answer. Change this input to practice.
    print(solve([3, 1], [2, 4], 5))
```

## Try it yourself

1. What will `solve([1], [2, 2], 3)` return?
2. Why keep both copies of 2 in the second example?

<details>
<summary>Check your answers</summary>

1. `[(1, 2), (1, 2)]`
2. A set loses repeated matches.

</details>

## Run locally

Open a terminal in this folder with Python 3 installed. No extra packages are needed.

```bash
python solution.py
python test_solution.py
```

The first command prints `[(1, 4), (3, 2)]`. The second runs [three checks](test_solution.py). In Jupyter, paste the solution into one cell and press **Shift + Enter**. Change the final example to test another input.
