def minimax(n, d, a, b, m):
    if d == 0 or isinstance(n, int): return n
    if m:
        v = -1e9
        for c in n:
            v = max(v, minimax(c, d-1, a, b, 0))
            a = max(a, v)
            if b <= a: break
        return v
    else:
        v = 1e9
        for c in n:
            v = min(v, minimax(c, d-1, a, b, 1))
            b = min(b, v)
            if b <= a: break
        return v

def build(f, d):
    return f.pop(0) if d == 0 else [build(f, d-1) for _ in range(2)]

# Sample Input:
# Enter flattened game tree: 3 5 6 9 1 2 0 -1
# Enter depth: 3
#
# Sample Output:
# Evaluated Value: 5

tree = list(map(int, input().split()))
depth = int(input())

print("Evaluated Value:", minimax(build(tree, depth), depth, -1e9, 1e9, 1))
