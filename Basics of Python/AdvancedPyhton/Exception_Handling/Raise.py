def checkage(age):
    if age<18:
        raise ValueError("Age must be greater then 18")
try:
    checkage(12)
except ValueError as e:
    print('error message:',e)