W = int(input())
S = [input() for _ in range(2)]

T = [[0] * W for _ in range(2)]
for i in range(2):
    for j in range(W):
        if S[i][j] == '#':
            T[i][j] = -1
            continue
        if j != 0 and S[i][j - 1] == '.': # 左
            T[i][j] += 1
        if j != W - 1 and S[i][j + 1] == '.': # 右
            T[i][j] += 1
        if S[1 - i][j] == '.': # 上下
            T[i][j] += 1

for k in range(3, 0, -1):
    for i in range(2):
        for j in range(W):
            if T[i][j] == k:
                T[i][j] = -1
                if j != 0: # 左
                    T[i][j - 1] -= 1
                if j != W - 1: # 右
                    T[i][j + 1] -= 1
                T[1 - i][j] -= 1 # 上下

ans = 0
for i in range(2):
    for j in range(W):
        if T[i][j] == 0:
            ans += 1
print(ans)