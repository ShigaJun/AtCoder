import math

X = int(input())
if -10 < X < 10:
    print(math.floor(X / 10))
    exit()
ans = int(str(X)[:-1])

if X % 10 == 0 or X > 0:
    print(ans)
else:
    print(ans - 1)