# cook your dish here
t = int(input())

for _ in range(t):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))

    extra = x - sum(a)

    if a.count(extra) == 1:
        print("YES")
    else:
        print("NO")