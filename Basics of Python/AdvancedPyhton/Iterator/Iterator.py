li=[10,20,30,40]
print(type(li),li)

iterator=iter(li)
print(type(iterator),iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
#print(next(iterator))     #StopIteration

#ITERATOR : insted of printing everything by using iterator we can print when ever we want