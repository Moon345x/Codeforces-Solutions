binary=input()
cont=0
n=len(binary)
aux=0
for i in range(n-1,-1,-1):
    if binary[i]=='1':
        cont=cont+2**aux
    aux=aux+1
cont=cont%12
print(cont)