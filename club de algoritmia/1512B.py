t = int(input())
for _ in range(t):
    n = int(input())
    fila = []
    columna = []
    table = [['' for i in range(n)] for i in range(n)]

    for i in range(n):
        line = input()
        for j in range(n):
            table[i][j] = line[j]
            if line[j] == '*':
                fila.append(i)
                columna.append(j)

    if fila[0] == fila[1] and fila[0] == 0:
        table[fila[0]+1][columna[0]] = '*'
        table[fila[0]+1][columna[1]] = '*'
    elif fila[0] == fila[1] and fila[0] >0:    
        table[fila[0]-1][columna[0]] = '*'
        table[fila[0]-1][columna[1]] = '*'
    elif columna[0] == columna[1] and columna[0] == 0:
        table[fila[0]][columna[0]+1] = '*'
        table[fila[1]][columna[0]+1] = '*'
    elif columna[0] == columna[1] and columna[0] > 0:
        table[fila[0]][columna[0]-1] = '*'
        table[fila[1]][columna[0]-1] = '*'
    else:
        table[fila[0]][columna[1]] = '*'
        table[fila[1]][columna[0]] = '*'

    for i in range(n):
        linea = ''.join(table[i])
        print(linea)