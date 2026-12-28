# cook your dish here

t = int(input())

for _ in range(t):
    n = int(input())

    adj = [[] for _ in range(n + 1)]

    for _ in range(n - 1):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)

    ans = [0] * (n + 1)
    stack = [(1, -1, 0)]

    while stack:
        node, parent, depth = stack.pop()

        ans[node] = 1 if depth % 2 == 0 else 2

        for child in adj[node]:
            if child != parent:
                stack.append((child, node, depth + 1))

    print(*ans[1:])
