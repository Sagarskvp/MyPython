def fact(n):
    fact=1
    for i in range(n+1):
        if i>0:
            fact *=i
        yield fact

n=int(input())
for i in fact(n):
    print(i)