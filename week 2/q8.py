import re

T = int(input())

for _ in range(T):
    pattern = input()
    try:
        re.compile(pattern)
        # Extra validation: reject adjacent quantifiers
        if any(q1+q2 in pattern for q1 in "*+?" for q2 in "*+?"):
            print("False")
        else:
            print("True")
    except re.error:
        print("False")
