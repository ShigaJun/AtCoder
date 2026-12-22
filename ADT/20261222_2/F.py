from itertools import combinations
from copy import deepcopy

H = [0] * 2
W = [0] * 2

H[0], W[0] = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H[0])]
H[1], W[1] = map(int, input().split())
B = [list(map(int, input().split())) for _ in range(H[1])]

diffH = H[0] - H[1]
diffW = W[0] - W[1]

h = [x for x in range(H[0])]
w = [x for x in range(W[0])]
lh = list(combinations(h, diffH))
lw = list(combinations(w, diffW))

ans = "No"
for i in range(len(lh)):
    A2 = []
    for x in range(H[0]):
        if i not in lh:
            A2.append(A[x])
    for j in range(len(lw)):
        A2 = list(zip(*A2))
        for y in lw[j]:
                A2.pop(y)
        A2 = list(zip(*A2))
        if A2 == B:
            ans = "Yes"
print(ans)