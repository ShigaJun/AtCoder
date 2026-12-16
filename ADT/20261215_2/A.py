S = input()
s = ""

for i in range(len(S)):
  if S[i] != '.':
    s += S[i]

print(s)