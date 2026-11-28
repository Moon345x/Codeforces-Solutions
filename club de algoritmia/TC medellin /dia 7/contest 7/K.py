def solve(a,b,k,n):
    l=0
    r=n-1
    sum=0
    while(k>0):
        if a[l]>=b[r]:
            break
        a[l]=b[r]
        r-=1
        l+=1
        k-=1
    for i in a:
        sum+=i
    return sum
    

t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    line1=list(map(int, input().split()))
    line2=list(map(int, input().split()))
    line1.sort()
    line2.sort()

    print(solve(line1,line2,k,n))
