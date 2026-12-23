T = int(input())

for _ in range(T):
    N, H = map(int, input().split())
    t = [0] * (N + 1)
    l = [H] * (N + 1)
    u = [H] * (N + 1)
    for j in range(1, N + 1):
        t[j], l[j], u[j] = map(int, input().split())

    L = U = H
    ok = True
    for i in range(1, N + 1):
        L = max(l[i], L - (t[i] - t[i - 1]))
        U = min(u[i], U + (t[i] - t[i - 1]))
        if L > U:
            ok = False
            break
    if ok:
        print("Yes")
    else:
        print("No")