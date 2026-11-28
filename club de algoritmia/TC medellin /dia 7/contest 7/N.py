from collections import Counter

line = input()
conteo = Counter(line)
impares = sum(1 for frecuencia in conteo.values() if frecuencia % 2 != 0)

if impares == 0 or impares % 2 != 0:
    print("First")
else:
    print("Second")