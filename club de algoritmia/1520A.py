def solve(line):
    existentes=[]
    existentes.append(line[0])
    for i in line[1:]:
        if i != existentes[-1]:
            existentes.append(i)
    seteado=set(existentes)
    if len(seteado) == len(existentes):
        return "YES"
    else:
        return "NO"


t=int(input())
for _ in range(t):
    a=int(input())
    line=input()
    print(solve(line))
    

