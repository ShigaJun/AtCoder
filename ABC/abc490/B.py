N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

ans = [0] * N
for i in range(N):
    B.append(B.pop(0))
    for j in range(N):
        if A[j] == B[j]:
            ans[i] += 1
print(max(ans))