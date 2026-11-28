
t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()
    
    k = s.count('0')
    is_sorted = True
    
    for j in range(k):
        if s[j] == '1':
            is_sorted = False
            break
    
    if is_sorted:
        print("Bob")
    else:
        print("Alice")
        
        indices_a_cambiar = []

        for j in range(k):
            if s[j] == '1':
                indices_a_cambiar.append(str(j + 1)) 
                
        for j in range(k, n):
            if s[j] == '0':
                indices_a_cambiar.append(str(j + 1))
        
        print(len(indices_a_cambiar))
        print(" ".join(indices_a_cambiar))
