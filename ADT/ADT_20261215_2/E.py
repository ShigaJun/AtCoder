from collections import Counter

N = int(input())
S = [input() for _ in range(N)]
c = Counter(S)
c2 = c.copy()

for i in range(N):
    if c[S[i]] - c2[S[i]] == 0:
        print(S[i])
    else:
        print(S[i] + '(' + str(c[S[i]] - c2[S[i]]) + ')')
        
    c2[S[i]] -= 1