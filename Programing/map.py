#map is a method 
# map(function, iterable_object) ---> iterator object

def double(x):
    return x*2

li=[2,3,4,5]
double_li=list(map(double,li))
print(double_li)

tup=('10','20','30')
print(tup) #('10', '20', '30')
tup=tuple(map(int,tup))
print(tup)


li2=[1,5,66]
print(li2)
n_li2=list(map(float,li2))
print(n_li2)