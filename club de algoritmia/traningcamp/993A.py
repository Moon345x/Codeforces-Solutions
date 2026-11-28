def llenarRotado(minXr, maxXr, minYr, maxYr):
    rotado = []
    if (maxYr - minYr) % 2 == 0:
        for i in range(maxYr, minYr, -1):
            for j in range((maxXr - minXr)//2 + minXr - 1, minXr, -1):
                rotado.append([j, i])
    return rotado
line1=list(map(int, input().split()))
maxXc=max(line1[0],line1[2],line1[4],line1[6])
maxYc=max(line1[1],line1[3],line1[5],line1[7])
minXc=min(line1[0],line1[2],line1[4],line1[6])
minYc=min(line1[1],line1[3],line1[5],line1[7])
punta1=[minXc,minYc]
punta2=[minXc,maxYc]
punta3=[maxXc,minYc]
punta4=[maxXc,maxYc]

line2=list(map(int, input().split()))
maxXr=max(line2[0],line2[2],line2[4],line2[6])
minXr=min(line2[0],line2[2],line2[4],line2[6])
maxYr=max(line2[1],line2[3],line2[5],line2[7])
minYr=min(line2[1],line2[3],line2[5],line2[7])
rotado=llenarRotado(minXr, maxXr, minYr, maxYr)
print(rotado)
