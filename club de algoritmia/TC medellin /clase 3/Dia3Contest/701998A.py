def opc1(words,pss):
    for word in words:
        if word==pss:
            return "YES"
    find1,find2=0,0
    for word in words:
        if word[0]== pss[1]:
            find1=1
        if word[1]== pss[0]:
            find2=1
        if find2+find1==2:
            return "YES"
    word=reversed(word)
    for word in words:
        if word==pss:
            return "YES"
    return "NO"
pss=input()
n=int(input())
words=[]
finda=-1
findb=-1
for _ in range(n):
    words.append(input())
print(opc1(words,pss))



