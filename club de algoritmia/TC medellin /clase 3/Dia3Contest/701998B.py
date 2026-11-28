n=int(input())
h,m=map(int,input().split())
tiempo=h*60 +m
count=0

while(True):
    tiempomanipulado=tiempo-count*n
    if tiempomanipulado<0:
        tiempomanipulado+=24*60 
    hora=tiempomanipulado//60
    minutos=tiempomanipulado%60
    if '7' in str(hora) or '7' in str(minutos):
        print(count)
        break
    count+=1
