# cook your dish here
t = int(input())

for _ in range(t):
    n, m, k = map(int, input().split())
    s = [input() for _ in range(n)]

    scores = [x.count('1') for x in s]
    ans = 0

    for j in range(m):
        count = 0

        for i in range(n):
            if scores[i] + (s[i][j] == '0') >= k:
                count += 1

        ans = max(ans, count)

    print(ans)