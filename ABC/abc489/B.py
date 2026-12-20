N, M = map(int, input().split())
s = set()

for i in range(M):
    A, B = map(int, input().split())
    s.add((min(A, B), max(A, B)))
    
print(len(s))