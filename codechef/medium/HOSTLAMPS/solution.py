# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    lamps = [False] * (n + 1)
    
    for k in range(1, n + 1):
        # Step 1: Toggle every multiple of k
        for multiple in range(k, n + 1, k):
            lamps[multiple] = not lamps[multiple]
            
        # Step 2: If lamp k is on, toggle lamp k + 1
        if lamps[k] and k + 1 <= n:
            lamps[k + 1] = not lamps[k + 1]
            
    print(sum(lamps[1:]))