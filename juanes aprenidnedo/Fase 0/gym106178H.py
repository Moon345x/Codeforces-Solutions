n=int(input())
line=list(map(int, input().split()))
dificil=0
cont=0
for i in range(n):
    actual=line[i]
    if actual>dificil:
        dificil=actual
        cont=cont+1
print(cont)