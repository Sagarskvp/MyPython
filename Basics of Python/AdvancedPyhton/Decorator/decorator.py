# def decorator(func):
#     def wrapper():
#         print("Before")
#         func()
#         print("After")
#     return wrapper
 
# @decorator
# def say_hello():
#     print("Hello")

# say_hello()

def decorator(func):
    def inner(name):
        if name=='sagar':
            print(name,'is learning python')
        else:
            func(name)
    return inner
    
@decorator
def choice(name):
    print(name,'is learning java')

choice('sagar')
choice('saha')

def smartdiv(func):
    def inner(a,b):
        if b==0:
            print("denominator should not be zero")
        else:
            func(a,b)
    return inner

@smartdiv
def div(a,b):
    print(a/b)

div(1,0)
div(2,1)

def repeat(num):
    def outer(func):
        def inner():
            for i in range(num):
                func()
        return inner
    return outer

@repeat(num=3)
def msg():
    print('hello')

msg()

