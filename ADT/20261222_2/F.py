from itertools import combinations

H1, W1 = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H1)]
H2, W2 = map(int, input().split())
B = [list(map(int, input().split())) for _ in range(H2)]

lH = list(combinations(list(range(H1)), H2))
lW = list(combinations(list(range(W1)), W2))

for cH in lH:
    for cW in lW:
        ok = True
        for i in range(H2):
            for j in range(W2):
                if A[cH[i]][cW[j]] != B[i][j]:
                    ok = False
                    break
        if ok:
            print("Yes")
            exit()
print("No")