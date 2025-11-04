# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import combinations

# Read input
n = int(input())
letters = input().split()
k = int(input())

# Generate all combinations of length k
all_combinations = list(combinations(letters, k))

# Count combinations that contain at least one 'a'
count_with_a = sum(1 for combo in all_combinations if 'a' in combo)

# Compute probability
probability = count_with_a / len(all_combinations)

# Print result rounded to 4 decimal places
print(f"{probability:.4f}")

