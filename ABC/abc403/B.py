T = input()
U = input()

for i in range(len(T) - len(U) + 1):
    if U[0] == T[i] or T[i] == '?':
        for j in range(1, len(U)):
            if U[j] == T[i + j] or T[i + j] == '?':
                continue
            else:
                break
        else:
            print("Yes")
            exit()
print("No")