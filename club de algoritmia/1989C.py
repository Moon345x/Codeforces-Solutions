t = int(input())
for _ in range(t):
    n=int(input())
    line1=list(map(int,input().split()))
    line2=list(map(int,input().split()))
    
    bonitospa1,bonitospa2=0,0
    megabonitos=0
    malitos=0
    
    for i,j in zip(line1,line2):
        if i > j:
            bonitospa1+=i  
        elif j > i:
            bonitospa2+=j  
        elif i == 1:
            megabonitos+=1  
        elif i==-1:
            malitos+=1         

    for _ in range(megabonitos):
        if bonitospa1<bonitospa2:
            bonitospa1 += 1
        else:
            bonitospa2 += 1

    for _ in range(malitos):
        if bonitospa1>bonitospa2:
            bonitospa1 -= 1
        else:
            bonitospa2 -= 1
    print(min(bonitospa1,bonitospa2))