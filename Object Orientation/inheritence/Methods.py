class student:
    def cook(self):
        print("student is cooking")
    def play(self):
        print("playing cricket")

class employee(student):
    def work(self):
        print("employee is working")
    def cook(self):
        print("employee is cooking")

e=employee()
e.play()

'''
work():specialized method: only in chil class
play():Inherited method: used as it is in child class
cook():Overrriden method: change implementation in child class
'''



