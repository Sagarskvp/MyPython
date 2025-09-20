#list_name[start:end:steps]

l1=[10,20,30,40,50,60]
sub_list=l1[::]
print(sub_list)

sub_list2=l1[1::]
print(sub_list2)

sub_list3=l1[::2]
print(sub_list3)

sub_list4=l1[::-1]
print(sub_list4)

sa=str(input())
reverse=sa[::-1]
print(reverse)

'''
Q: what is the list slicing?
Is used to create sublist from main list.
Syntax: list name[start:end-1(stop):step]

reverse list: [::-1]
last ele: [-1::]
'''
n=input()
print(n[::-1])