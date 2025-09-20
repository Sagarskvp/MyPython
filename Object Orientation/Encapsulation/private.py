class demo1:
    def __init__(self,name):
        self.__name=name   #Private Variable
    
    def getName(self):
        return self.__name
    
    def setName(self,newName):
        self.__name=newName
    
d1=demo1('sagar')
# print(d1.name)  #error
print(d1.getName())   #sagar
d1.setName('chanuu')
print(d1.getName())

