
li=input("enter the space seperated elements")
print(li,type(li)) #10 20 <class 'str'>
li=li.split()
print(li)

li=list(map(int,li))
print(li)


tup=tuple(map(int,input("enter space seperated elements").split()))
print(tup)

li=list(map(int,input().split()))
print([i for i in li if i%2==0])
