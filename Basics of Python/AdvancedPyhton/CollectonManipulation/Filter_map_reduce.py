#map()   it accept map(function,iterable object)
#filter()   same ^
li=[1,2,3,4]

def double(num):
    return num*2

double_li=list(map(double,li))
print(double_li)


#filter() is the result is false then it wont
#return anything if it is true then it return that value

def checkEven(num):
    return num % 2 == 0

even_li=list(filter(checkEven,li))
print(even_li)

#map()
from functools import reduce
def multiplication(a,b):
    return a*b

res=reduce(multiplication,li)
print("multiplication is",res)