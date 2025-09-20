#SINGLE INHERITENCE
class demo1:
    def disp1(self):
        print("inside disp1")

class demo2(demo1):
        pass

d2=demo2()
d2.disp1()

