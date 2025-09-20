l1=list('sag')
print(l1) #['s', 'a', 'g']

l2=list((10,20))
print(l2)

l3=list({122,344})
print(l3)

l4=list({'name':'sagar','age':23})
print(l4)

l5=list(range(1,11))
print(l5)


tup1=tuple([10,20,300])
print(tup1)
tup2=tuple({100,200})
print(tup2)
tup3=tuple(range(1,11))
print(tup3)
tup4=tuple('sagar')
print(tup4)
tup5=tuple({'name':'sagar','age':34})
print(tup5)



# set(iteerable_object):
s1=set([10,20,30,30,30])
print(s1)
s2=set((20,30,40))
print(s2)
s3=set('sagar')
print(s3)


#dict(iterable_object:key:value)
d1=dict((['name','sagar'],['age',22]))
for i in d1.items():
    print(i)

