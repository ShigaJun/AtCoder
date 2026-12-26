W = int(input())
S = [input() for _ in range(2)]

# 状態0：j列にはバッジをつけない
# 状態1：j列の1段目にバッジをつける
# 状態2：j列の2段目にバッジをつける
dp = [[-float('inf')] * 3 for _ in range(W + 1)]

dp[0][0] = 0
for j in range(1, W + 1):
    dp[j][0] = max(dp[j - 1][0], dp[j - 1][1], dp[j - 1][2])
    for i in range(1, 3):
        if S[i - 1][j - 1] == '.':
            dp[j][i] = max(dp[j - 1][0], dp[j - 1][3 - i]) + 1

print(max(dp[W][0], dp[W][1], dp[W][2]))