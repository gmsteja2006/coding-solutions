# cook your dish here
import sys

t = int(sys.stdin.readline())

for _ in range(t):
    n, x, y = map(int, sys.stdin.readline().split())
    A = list(map(int, sys.stdin.readline().split()))
    B = list(map(int, sys.stdin.readline().split()))

    x -= 1
    y -= 1

    bx, by = B[x], B[y]
    l, r = min(bx, by), max(bx, by)

    ans = A[x] * A[y]

    for i in range(n):
        if l < B[i] < r:
            ans += A[i] * (A[x] + A[y])

    print(ans)