t=int(input())
validos = [int(str(d) * l) for l in range(1, 10) for d in range(1, 10)]

def solve(validos,n):
    for i in range(80,0,-1):
        if n>=validos[i]:
            return i+1
    return 1
for _ in  range(t):
    n=int(input())
    print(solve(validos,n))
    
            