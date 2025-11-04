# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter

# Read number of shoes
X = int(input())

# Read shoe sizes in inventory
shoe_sizes = list(map(int, input().split()))
inventory = Counter(shoe_sizes)

# Read number of customers
N = int(input())

# Initialize total earnings
earnings = 0

# Process each customer
for _ in range(N):
    size, price = map(int, input().split())
    if inventory[size] > 0:
        earnings += price
        inventory[size] -= 1  # Shoe is sold, reduce the count

print(earnings)
