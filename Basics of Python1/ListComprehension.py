#when we have only if part then write after for loop
l1=[1,2,3,4,5]
duplicate_l1=[i for i in l1]
print(duplicate_l1)
even=[i for i in l1 if i%2==0]
print(even)
sq_list=[i**2 for i in l1]
print(sq_list)
new_list=[ele+2 for ele in l1]
print(new_list)


#when we have if-else both write it before for loop
even_odd =['even' if i%2==0 else 'odd' for i in l1]
print(even_odd)

#multiple for loops inside list comprehension
l2=[[10,20],[30,40],[50,60]]

new_li=[ele for i in l2 for ele in i]
print(new_li)


#cartition posibilities
sag=[[i,j,k] for i in range(0,2) for j in range(0,3) for k in range(0,2) if i+j+k !=2]
print(sag)