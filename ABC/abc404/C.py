N, M = map(int, input().split())

d = {x: [] for x in range(1, N + 1)}
for _ in range(M):
    A, B = map(int, input().split())
    d[A].append(B)
    d[B].append(A)

for i in range(1, N + 1):
    if len(d[i]) != 2:
        print("No")
        exit()

visited = [False] * N

stack = [1]
while stack:
    n = stack.pop()
    if visited[n - 1]:
        continue
    visited[n - 1] = True
    for i in d[n]:
        stack.append(i)

if all(visited):
    print("Yes")
else:
    print("No")