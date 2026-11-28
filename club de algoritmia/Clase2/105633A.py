def calculo(cinta):
    if not cinta:
        return 0
    
    colorIinicial = min(cinta)
    pasos = 1
    
    sub_segmento = []

    for color in cinta:
        if color == colorIinicial:
            if sub_segmento:
                pasos += calculo(sub_segmento)
                sub_segmento = []
        else:
            sub_segmento.append(color)
            
    if sub_segmento:
        pasos += calculo(sub_segmento)
        
    return pasos

n = int(input())
cinta = list(map(int, input().split()))

print(calculo(cinta))