def comprobar(palabra,oculta):
    resultado=""
    for i in range(5):
        if palabra[i] not in oculta:
            resultado+="X"
        elif oculta[i]==palabra[i]:
            resultado+="*"
        else:
            resultado+="!"
    return resultado
n=int(input())
lines=[]
for _ in range(n):
    lines.append(input())
g=int(input())
secreta=lines[0]
resultados=[]
for _ in range(n):
    resultados.append(comprobar(lines[_],secreta))
for _ in range(g):
    print(resultados.count(input()))





    

            
            



