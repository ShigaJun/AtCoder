N, M, Q = map(int, input().split())

l = [set() for _ in range(N)]
s = set()
for i in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        X, Y = q[1], q[2]
        l[X - 1].add(Y)
    elif q[0] == 2:
        X = q[1]
        s.add(X)
    else:
        X, Y = q[1], q[2]
        if X in s:
            print("Yes")
            continue
        if Y in l[X - 1]:
            print("Yes")
        else:
            print("No")