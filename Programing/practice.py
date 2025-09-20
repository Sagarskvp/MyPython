name,*marks=['sagar',10,20,30,40]
print(name,marks)


#enumerate
li=[10,20,30]
for idx,ele in enumerate(li):
    print(idx,ele)

#.............
lii=list(map(int,input().split()))
even,odd=0,0
for i in lii:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1

print(even)
print(odd)