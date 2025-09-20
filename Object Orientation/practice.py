class employe:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def work(self):
        print(self.name,'is working')

e1=employe('sagar',23)
e1.work()
