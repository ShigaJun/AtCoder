S = list(input()) 
for i in range(26):
    if not chr(97 + i) in S:
        print(chr(97 + i))
        exit()