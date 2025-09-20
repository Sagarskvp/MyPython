class demo1:
    def __init__(self,name):
        self.__name=name   #Private Variable
      
d1=demo1('sagar')
#print(d1.__name)  #error
print(d1._demo1__name)
'''
1.name mangling is a process of provoiding new name to the private variables

2.this new names will be automatically provited by python for all priiivate members

3.new name will be provided in the formate:
objectName._className__variableName
'''   

