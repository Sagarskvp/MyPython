from abc import ABC,abstractmethod
class vehicle(ABC):
    def __init__(self,n):
        self.no_of_tyres=n
    @abstractmethod
    def start(self):
        pass
    def disp(self):       #(concreet method)
        print("start")

class bike(vehicle):
    
    def start(self):
        print("start with kick")
    def disp(self):
        print("sagr")
        

class scoooty(vehicle):
    def __init__(self):
        self.no_of_tyres=2
    def start(self):
        print("start with self")

class car(vehicle):
    def __init__(self):
        self.no_of_tyres=4
    def start(self):
        print("start with key")

bike=bike(4)
bike.start()
bike.disp()