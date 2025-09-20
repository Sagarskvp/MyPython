# class demo1:
#     def disp1(self):
#         print("inside disp1")

# class demo2:
#     def disp2(self):
#         print("inside disp2")

# class demo3(demo1,demo2):
#     pass

# d3=demo3()
# d3.disp1()
# d3.disp2()



# class demo1:
#     def disp(self):
#         print("inside disp1")

# class demo2:
#     def disp(self):
#         print("inside disp2")

# class demo3(demo1,demo2):
#     pass

# d3=demo3()
# d3.disp()


# class demo1:
#     def disp(self):
#         print("inside disp1")

# class demo2:
#     def disp1(self):
#         print("inside disp2")

# class demo3(demo1,demo2):
#     pass

# d3=demo3()
# d3.disp1()


class demo1:
    def __init__(self):
       self.x=100
class demo2:
    def __int__(self):
        self.x=200
class demo3(demo2,demo1):
    pass

d3=demo3()
print(d3.x)

#MRO (method resolution order)