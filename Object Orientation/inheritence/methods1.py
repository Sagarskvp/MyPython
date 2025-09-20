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