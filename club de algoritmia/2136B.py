t = int(input())

def comprobar(line, k, n):
    if k == 1:
        return 1 not in line
    ones = sum(line[:k])
    if ones == k:  
        return False
    for i in range(1, n - k + 1):
        ones += line[i + k - 1] - line[i - 1]
        if ones == k:
            return False
    return True

def solve(line, n):
    para0 = n
    para1 = 1
    fline = []
    for i in range(n):
        if line[i] == 0:
            fline.append(para0)
            para0 -= 1
        else:
            fline.append(para1)
            para1 += 1
    return map(str, fline) 

for _ in range(t):
    n, k = map(int, input().split())
    line = list(map(int, input().strip())) 
    
    if comprobar(line, k, n):
        fline = " ".join(solve(line, n))
        print("YES")
        print(fline)
    else:
        print("NO")