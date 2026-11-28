from collections import Counter
t=int(input())
for _ in range(t):
    k=int(input())
    line=list(map(int,input().split()))
    contados=Counter(line)
    band=False
    for i in line:
        if contados[i]>1:
            band=True
            break
    if band:
        print("YES")
    else: print("NO")

#version optimizada
""""t=int(input())
for _ in range(t):
    k=int(input())
    line=set(map(int,input().split()))
    if len(line)<k:
        print("YES")
    else:print("NO")"""