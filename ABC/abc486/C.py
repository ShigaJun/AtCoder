N, K = map(int, input().split())
S = list(input())

l = [[] for _ in range(K)]
for i in range(N):
    j = i % K
    l[j].append(S[i])

ans = 0
for k in range(K):
    cnt = 0
    for j in range(len(l[k])):
        if (j == 0 and l[k][j] == 'o') or (l[k][j - 1] == '.' and l[k][j] == 'o'):
            cnt += 1
    ans += cnt

print(ans)