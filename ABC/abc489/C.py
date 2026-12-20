from bisect import bisect_left, bisect_right

N, Q = map(int, input().split())
l = []
r = []

for _ in range(N):
    L, R = map(int, input().split())
    l.append(L)
    r.append(R)
l.sort()
r.sort()

ans = 0
for i in range (Q):
    S, E = map(int, input().split())
    print((N - bisect_left(l, E)) + bisect_right(r, S))