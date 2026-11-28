def is_palindrome(aux):
    n=len(aux)
    i,d=0,n-1
    for _ in range(n/2):
        if aux[i]!=aux[d]:
            return False
        i=i+1
        d=d-1
    return True


line=input()
dic = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

line=line.lower()
aux=''
for i in range(len(line)):
    if line[i] in dic:
        aux=aux+line[i]
if is_palindrome(aux):
    print("Y")
else:
    print("N")