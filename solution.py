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
