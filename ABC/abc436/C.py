N, M = map(int, input().split())

s = set()
ans = 0

for i in range(M):
    R, C = map(int, input().split())
    S = [(R - 1, C - 1), (R, C - 1), (R - 1, C), (R, C)]
    if all(x not in s for x in S):
        s.update(S)
        ans += 1

print(ans)