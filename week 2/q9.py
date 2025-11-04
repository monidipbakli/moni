from collections import OrderedDict

# Read inputs
n = int(input())
initial_elements = list(map(int, input().split()))
num_commands = int(input())

# Create an ordered set using OrderedDict to preserve order
ordered_set = OrderedDict()
for item in initial_elements:
    ordered_set[item] = None

for _ in range(num_commands):
    command = input().split()
    if command[0] == "pop":
        if ordered_set:
            ordered_set.popitem(last=False)  # pop first inserted
    elif command[0] == "remove":
        try:
            del ordered_set[int(command[1])]
        except KeyError:
            pass
    elif command[0] == "discard":
        ordered_set.pop(int(command[1]), None)

# Print the sum of the remaining elements
print(sum(ordered_set.keys()))