'''
1.Conditional: if-else, if-elif
2..Looping: for, while
3.Jumping : break, continue, pass
'''

'''def checkage(age):
    if(age>18):
        print("age is greater than 18")
    else:
        print("age is not greater  than 18")
checkage(19)
'''

def agecheck(age):
    if(age<18):
        print("child")
    elif(age>18 and age<65):
        print("Adult")
    elif(age>65):
        print("senior citizen")


agecheck(int(input("enter the number")))    