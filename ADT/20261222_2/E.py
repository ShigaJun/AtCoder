N, M, Q = map(int, input().split())

d = {x: set() for x in range(1, N + 1)}
s = set()
for i in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        X = q[1]
        Y = q[2]
        d[X].add(Y)
    elif q[0] == 2:
        X = q[1]
        s.add(X)
    else:
        X = q[1]
        Y = q[2]
        if X in s:
            print("Yes")
            continue
        if Y in d[X]:
            print("Yes")
        else:
            print("No")