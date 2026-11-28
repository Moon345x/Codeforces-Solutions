line=input() # cadena de texto ejemplo=turbin
# line=int(input()) # un solo numero ejemplo=67
# line=list(map(int,input().split())) # linea con varios numeros # 1 2 3 4 5 
caracter=line[0]
subcadena=line[0:2]  
score=0
for i in range(len(line)):

    if line[i:i+2]=="ha":
        score+=1
    elif line[i:i+5]=="boooo":
        score+=-1
    elif line[i:i+5]=="bravo":
        score+=3
print(score)

