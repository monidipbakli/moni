def print_rangoli(size):
    # your code goes here
    import string
    alphabet = string.ascii_lowercase

    # List to hold each line of the rangoli
    lines = []

    for i in range(size):
        # Left side: decreasing letters from size-1 to i+1
        left = alphabet[size-1:i:-1]
        # Center letter
        center = alphabet[i]
        # Right side: increasing letters from i+1 to size (not used here because reversed left already includes them)
        right = alphabet[i+1:size]

        # Full row pattern
        row = '-'.join(left + center + left[::-1])
        # Center it with hyphens to the correct width
        lines.append(row.center(4 * size - 3, '-'))

    # Mirror top half below the middle row
    full_rangoli = lines[::-1] + lines[1:]
    
    # Print each line
    for line in full_rangoli:
        print(line)

if __name__ == '__main__':
    n = int(input())
    print_rangoli(n)