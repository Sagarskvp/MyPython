class student:
    college_name="SVCE"
    def get_info(self):
        print("College name is:",student.college_name)

    @classmethod
    def change_name(cls,new_name):
        cls.college_name=new_name

s1=student()
s1.get_info()   #College name is: SVCE
student.change_name('skvp')
s1.get_info()   #College name is: skvp
