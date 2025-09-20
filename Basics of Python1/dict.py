'''
1. In dict we can not storee duplicate keys.
2.in dict we can store duplicate values
3.dictionaries are mutable.
'''

d1={'name':'sagar','age':22,'age':29,'phone':3245532}
print(d1,type(d1))

d1['name']='saha'
print(d1)

marks={'E':22,'M':22,'ss':22}
print(marks)

for i in d1.keys():
    print(i)    

for i in d1.values():
    print(i)

for i in d1.items():
    print(i)

