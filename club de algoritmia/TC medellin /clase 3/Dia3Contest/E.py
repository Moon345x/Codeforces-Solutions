n = int(input())
line = list(map(int, input().split()))
inicio = 0
final = 0
subs = []
actu = line[0]
for i in range(1, n):
    if actu != line[i]:
        subs.append(i - inicio)
        actu = line[i]
        inicio = i
subs.append(n - inicio)
solve = 0
for i in range(1, len(subs)):
    ln = subs[i]
    lnpass = subs[i-1]
    
    if lnpass == ln:
        solve = max(solve, ln * 2)
    if lnpass < ln:
        solve = max(solve, lnpass * 2)
    if ln < lnpass:
        solve = max(solve, ln * 2)

print(solve)