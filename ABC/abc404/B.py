N = int(input())
S = []
T = []
for i in range(N):
    S.append(list(input()))
for i in range(N):
    T.append(list(input()))

U = [S] * 4
for i in range(1, 4):
    U[i] = [list(x) for x in zip(*U[i - 1])]
    for j in range(N):
        U[i][j].reverse()

cnt = [0]* 4
for i in range(4):
    for j in range(N):
        for k in range(N):
            if U[i][j][k] != T[j][k]:
                cnt[i] += 1

for i in range(len(cnt)):
    cnt[i] += i
print(min(cnt))