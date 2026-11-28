def solve(array,n):
    array=sorted(array)
    f=n
    minimo=50
    turbin=0
    for x in range(n):
        turbin=x
        for y in range(f-1,x-1,-1):
            aux=array[x]+array[y]
            if (aux)%2==0:
                minimo=min(minimo,turbin)
            turbin+=1
        f-=1
    return minimo


t=int(input())
for _ in range(t):
    n=int(input())
    array=map(int, input().split())
    print(solve(array,n))

