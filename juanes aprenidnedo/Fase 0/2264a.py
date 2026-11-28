t = int(input())
for i in range(t):
    n = int(input())
    line = list(map(int, input().split()))
    descolocados = []
    

    for j in range(n):  
        if line[j] != j + 1:
            descolocados.append(line[j])

    if descolocados[::-1] == sorted(descolocados):
        print("YES")
    else:
        print("NO")