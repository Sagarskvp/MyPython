#class based variable are static variables (common data for all obejects)
#instance based variable here sperete copy is created and maintained in the memory of each object of the class
class bank:
    bank_name='SBI'
    def __init__(self,name,age,bal):
        self.user_name=name
        self.age=age
        self.user_balance=bal
    
    def get_info(self):
        print(f'''user name:{self.user_name} and 
            user balance:{self.user_balance}
            for bank:{bank.bank_name}''')

b1=bank('sagar',22,23411)
print(b1.bank_name)   #SBI
print(bank.bank_name) #SbI
b1.get_info()
