N = int(input())
A = list(map(int, input().split()))
d = {i: 0 for i in range(1, N + 1)}
S = set()

i = 1
while 0 in d.values():
    if A[i - 1] not in S:
        d[i - 1] = A[i - 1]
        S.add(A[i - 1])
        i = A[i - 1]
    else:
        d[i - 1] = i
        S.add(i)
        if i in S:
            while i in S:
                j = min(d.values(i))
                d[j] = j
                i = j
        if 0 in d.values():
            i = min(d.values(0))

ans = 0
for i in range(N):
    if A[i] == d[i]:
        ans += 1
print(ans)