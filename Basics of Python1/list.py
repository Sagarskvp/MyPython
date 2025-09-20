'''
1. In list we can store homogeneous as well as heterogenious data.
2. In list we can store duplicaate values.
3. List is an ordered collection of data.Order of insertion will remain as it is.
4. List are mutable.Once we declare the list we can modifiy it.

'''
li1=[10,20,30,40.45,True,'sag',20]
print(li1,type(li1))

#append(): Will add element at the end of the list
li1.append(2023)
print(li1)

print(li1[1])

#insert(index, element)
li1.insert(1,'sagar')
print(li1)

#remove(ele): Removes the first occurence of the specified ele.
li1.remove(10)
print(li1)

#in and not in Operator:
print(23 in li1)#False
print('sag' in li1)

#pop():Without argument will delete and return last ele from list.
sa=li1.pop()
print(sa)
print(li1)

#pop(): With argument will delete the ele, at specific index
sa1=li1.pop(1)
print(sa1)
print(li1)

#del keyword:
# li1.pop(1)

del li1[1]
print(li1)

#del li1
print(li1)