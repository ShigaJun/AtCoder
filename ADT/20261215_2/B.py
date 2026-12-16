H, W = map(int, input().split())

if W * (100 ** 2) >= 25 * (H ** 2):
    print("Yes")
else:
    print("No")