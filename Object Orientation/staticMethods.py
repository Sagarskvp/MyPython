class mathoporations:
    @staticmethod
    def add_numbers(a,b):  #we no need to pass self parameter in static method
        return a+b         #because we no need to create object we can use directly the clase name not access like mathoporations.add_numbers(5,3)
    
    def caci(self):
        pass

result=mathoporations.add_numbers(5,3)
print(result)

m=mathoporations()
print(m.add_numbers(10,5))