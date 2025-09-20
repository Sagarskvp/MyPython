'''
1.in set we can store both homogenious as well as heterogenious data
2.set is an unorderd collection of data.
3.set does not support indexing of data.
4.In set we can not store duplicates.
5.sets are mutable.
'''

s1={10,True,'sagar',10,20,55.55}
print(s1,type(s1))
#print(s1[0]) #Error

#add():used to add an element in the set.
s1.add(500)
print(s1)

s1.remove(500)
print(s1)

#pop(): without index will delete and return one ele.
poped_ele=s1.pop()
print(poped_ele)
print(s1)


#del s1

print(1000 in s1)