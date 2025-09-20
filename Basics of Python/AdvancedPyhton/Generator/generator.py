def disp():
    return 20
    print('sagar')
    return 20
    return 30

print(disp())  #20
print(disp())  #20


#the function which contain yield keyword then that fuction become generator function

def generator_func():
    print('hello')      
    yield 10
    print('bye')
    yield 20
    yield 30

ref = generator_func()         #if we call like this in generator function it will only create the generator iterator obejct
print(next(ref)) # hello 10
print(next(ref)) # bye 20
print(next(ref)) # 30


#fibonacci seres
# def fib(num):
#     a,b=0,1
#     for i in range(num):
#         print(a)
#         a,b=b,a+b

# fib(10)


def fib_gen(num):
    a,b=0,1
    for i in range(num):
        yield a
        a,b=b,a+b

ref=fib_gen(10)
print(next(ref)) #0
print(next(ref)) #1


# for i in range(5):
#     print(i)

# for i in ref:
#     print(i)

#---------------------------

generate_num=(i for i in range(1,1000000))
print(next(generate_num))
print(next(generate_num))
