from collections import Counter

N = int(input())
A = list(map(int, input().split()))

c = {x: 0 for x in range(1, N + 1)}
for a in A:
    c[a] += 1
l = [k for k, v in c.items() if v == 0]

ans = N
while len(l) != 0:
    ans -= 1
    tmp = A[l.pop() - 1]
    c[tmp] -= 1
    if c[tmp] == 0:
        l.append(tmp)

print(ans)