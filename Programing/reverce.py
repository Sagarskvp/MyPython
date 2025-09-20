#object.reverse() will reverse the original objec.
li=[10,22,3,4,56]
print("before reverse:",li)
li.reverse()
print("after reverse",li)


#(listreversed(object)):
li2=[11,22,3,44,55]
reverse_li2=list(reversed(li2))
print(li2)
print(reverse_li2)

li3=[1,5,2,9]
reverse_li3=list(reversed(li3)) #--->creating new reverse list (iterable obeject)
li3.reverse() #--->Reversing original list
print(li3)
print(reverse_li3)
