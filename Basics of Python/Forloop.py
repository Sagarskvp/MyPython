'''
for control_variable in range()
range(9)----> is end

'''

for i in 'sagar':
    print(i)
print(end="\n")

for j in [10,20,30]:
    print(j+2)
print(end="\n")

for i in range(1,11):
    print(2*i)


for i in range(11,21,2):
    print(i,end=" ")

#wap to print even numbers from 1-10.
for i in range(1,11):
    if (i%2)==0:
        print(i)


i=0
while(i<10):
    print(i+100)
    i=i+1


#WAP to print numbers from1-10 but if number is 6 thrn skip printing
for i in range(1,11):
    if i==6:
        continue
    elif i==7:
        continue
    print(i)
print()

#WAP to print numbers from 1-10 but if number is 5 then stop printing
for i in range(1,11):
    if i==5:
        break
    print(i)

#pass (Place holder for the feature code)
def sag():
    pass

for n in range(2,16):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        print(n)