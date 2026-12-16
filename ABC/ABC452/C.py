N = int(input())
A = [0] * N
B = [0] * N
for i in range(N):
    A[i], B[i] = map(int, input().split())
M = int(input())
S = []
d = [set() for _ in range(M)]

for _ in range(M):
    s = input()
    S.append(s)
    for i in range(N):
        if len(s) == A[i]:
            d[i].add(s[B[i] - 1])

for j in range(M):
    for i in range(N):
        if S[j][i] not in d[i]:
            print("No")
            break
    else:
        print("Yes")