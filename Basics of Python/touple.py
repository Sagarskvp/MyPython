'''
1. In tuple we can store homogeneous and heterogenious data
2.In touples we can store duplicate datas
3.Touples are ordered collection of data.
4.Touples arw Immutable: Once we declared the touple we cannot modify.
'''

t1=(10,22.23,'sagar',True,10)
print(t1)

print(t1[1])
#del t1
print(t1)

t2=(34,'jann',45)
t3=t1+t2
print(t3)

#create singleton tuple:
tup=(10,)
print(tup,type(tup))  #(10,) <class 'tuple'>

new_tup=(10,20,30,40)
#ele1=new_tup[0]
#ele2=new_tup[2]

ele1,ele2,ele3,ele4=new_tup
print("value of ele4",ele4)