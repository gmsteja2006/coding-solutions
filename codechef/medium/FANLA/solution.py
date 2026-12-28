# cook your dish here

n = int(input())
arr = list(map(int, input().split()))

first = {}
last = {}

for i in range(n):
    if arr[i] not in first:
        first[arr[i]] = i

    last[arr[i]] = i

ans = 0

for x in first:
    ans += last[x] - first[x]

print(ans)
