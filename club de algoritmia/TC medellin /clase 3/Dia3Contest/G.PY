t=int(input())
for _ in range(t):
    n=int(input())
    line=list(map(int,input().split()))

    sobrante=0
    posible=True
    for i in range(n):
        sobrante+=line[i]

        necesitado=i
        if sobrante<necesitado:
            posible=False
            break
        sobrante-=necesitado
    if posible:
        print("YES")
    else:
        print("NO")
