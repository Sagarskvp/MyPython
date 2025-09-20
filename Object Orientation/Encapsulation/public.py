'''
public-->variablename(a)
private-->__variablename(__a)
protected--> _variablename(_a)

public: It should be accessed inside the class, outside the class
protecteed: It should be accessed inside the same cclass in which we have declared and inside child class.
private: It should be accessed inside the same class in which we declared.
'''
class demo1:
    def __init__(self,name):
        self.name=name
    def disp1(self):
        print(self.name)
d1=demo1('sagar')
print(d1.name)
d1.disp1()

class demo2(demo1):
    def disp2(self):
        print(self.name)

d2=demo2('nithish')
print(d2.name)
d2.disp2()