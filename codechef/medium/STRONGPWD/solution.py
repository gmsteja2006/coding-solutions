# cook your dish here
import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    results = []
    
    for _ in range(t):
        n = int(input_data[idx])
        s = input_data[idx + 1]
        idx += 2
        
        operations = 0
        count = 1
        
        for i in range(1, n):
            if s[i] == s[i - 1]:
                count += 1
            else:
                operations += count // 3
                count = 1
                
        operations += count // 3
        results.append(str(operations))
        
    print("\n".join(results))

if __name__ == '__main__':
    solve()