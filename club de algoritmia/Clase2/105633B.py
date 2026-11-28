cuadrado1=list(map(int, input().split()))
cuadrado2=list(map(int, input().split()))
minXc =101
maxXc = -101
minYc = 101
maxYc = -101
minXr = 101
maxXr = -101
minYr = 101
maxYr = -101

for i in range(0, len(cuadrado1)-1, 2):
    if cuadrado1[i] > maxXc:
        maxXc = cuadrado1[i]
    if cuadrado1[i+1] > maxYc:
        maxYc = cuadrado1[i+1]
    if cuadrado1[i] < minXc:
        minXc = cuadrado1[i]
    if cuadrado1[i+1] < minYc:
        minYc = cuadrado1[i+1]
    if cuadrado2[i] > maxXr:
        maxXr = cuadrado2[i]
    if cuadrado2[i+1] > maxYr:
        maxYr = cuadrado2[i+1]
    if cuadrado2[i] < minXr:
        minXr = cuadrado2[i]
    if cuadrado2[i+1] < minYr:
        minYr = cuadrado2[i+1]

if minXr <= maxXc and minXr >= minXc or maxXr >= minXc and maxXr <= maxXc:
    if minYr <= maxYc and minYr >= minYc or maxYr >= minYc and maxYr <= maxYc:
        print("YES")
    else:
        print("NO")
elif minXc <= maxXr and minXc >= minXr or maxXc >= minXr and maxXc <= maxXr:
    if minYc <= maxYr and minYc >= minYr or maxYc >= minYr and maxYc <= maxYr:
        if minYc >= -
            print("YES")
        else:
            print("NO")
else:
    print("NO")