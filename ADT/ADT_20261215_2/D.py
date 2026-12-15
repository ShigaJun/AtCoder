N = int(input())
S = []
C = []

for i in range(N):
    si, ci = input().split()
    S.append(si)
    C.append(int(ci))
S.sort()

print(S[sum(C) % N])