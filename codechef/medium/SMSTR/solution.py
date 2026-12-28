# cook your dish here

t = int(input())

for _ in range(t):
    n = int(input())
    s = input()

    for i in range(n - 1):
        if s[i] > s[i + 1]:
            break
    else:
        i = n - 1

    print(s[:i] + s[i + 1:])
