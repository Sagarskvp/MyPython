#python doesnot support methodover loading only last method can be accessable the previous methods with the same name can not be accessable
class demo:
    def disp(self):
        print("inside disp with 0 para")

    def disp(self,a):
        print("inside disp with 1 para")

    def disp(self,a,b):
        print("inside disp with 2 para")

d=demo()
# d.disp()
# d.disp(10)
d.disp(10,20)