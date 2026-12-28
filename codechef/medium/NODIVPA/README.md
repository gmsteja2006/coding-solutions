# NODIVPA

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Non-Divisible Path Sums

You are given a tree with $N$ nodes, numbered from $1$ to $N$.

Assign an integer $A_i$ to each node $i$, with $1 \le A_i \le 10^{5}$, so that the following holds for **every simple path with at least two nodes** : the **sum of the values on the path is not divisible by the number of nodes on the path**.

Formally, for every simple path $v_1, v_2, \ldots, v_k$ with $k \ge 2$:

$(A_{v_1} + A_{v_2} + \cdots + A_{v_k}) \bmod k \ne 0$

Print **any** valid assignment. It can be shown that a valid assignment **always exists**.

 **Note:** 

- A tree is a connected undirected graph with no cycles.
- A simple path is a sequence of **distinct** nodes in which every two consecutive nodes are connected by an edge. A path and its reverse are the same path.
### Input Format
- The first line contains an integer $T$: the number of test cases.
- Each test case is described as follows:
- The first line contains an integer $N$: the number of nodes in the tree.
- Each of the next $N - 1$ lines contains two space-separated integers $u$ and $v$, denoting an undirected edge between nodes $u$ and $v$.
### Output Format

For each test case, print on a **separate line** $N$ space-separated integers $A_1, A_2, \ldots, A_N$: the values assigned to the nodes. Each value must be between $1$ and $10^{5}$.

If there are multiple valid assignments, **any** of them is accepted.

### Constraints
- $1 \le T \le 200$
- $2 \le N \le 100$
- $1 \le u, v \le N$
- $u \ne v$
- The given edges form a tree.
### Sample 1:
Input
Output
```
3
3
1 2
2 3
5
1 2
1 3
3 4
3 5
2
1 2
```
```
1 2 1
2 1 1 2 2
2 1
```
### Explanation:
- **Test case 1:** The values are $[1, 2, 1]$. The paths with at least two nodes are:
- $1 \to 2$ has sum $1 + 2 = 3$, which is not divisible by $2$.
- $2 \to 3$ has sum $2 + 1 = 3$, which is not divisible by $2$.
- $1 \to 2 \to 3$ has sum $1 + 2 + 1 = 4$, which is not divisible by $3$.
- **Test case 2:** The values are $[2, 1, 1, 2, 2]$.

For example:

- $1 \to 3$ has sum $2 + 1 = 3$, which is not divisible by $2$.
- $4 \to 3 \to 5$ has sum $2 + 1 + 2 = 5$, which is not divisible by $3$.
- $2 \to 1 \to 3 \to 4$ has sum $1 + 2 + 1 + 2 = 6$, which is not divisible by $4$.

All other paths also satisfy the condition, which you can check by listing all $10$ paths.

- **Test case 3:** The values are $[2, 1]$. The only path is $1 \to 2$, with sum $3$, which is not divisible by $2$.

## Solution

**Language:** Python  
**Runtime:** 0.10 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T15:36:50.290Z  

```py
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

```

---

[View on CodeChef](https://www.codechef.com/problems/NODIVPA)