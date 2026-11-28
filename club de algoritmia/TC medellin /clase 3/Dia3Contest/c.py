n=int(input())
line2=list(map(int,input().split()))
line2.sort()

opc1=max(line2[:n-1])-min(line2[:n-1])
opc2=max(line2[1:])-min(line2[1:])
print(min(opc1,opc2))