class PinError(Exception):  #base exception class
    pass
correctpin=1212
pin=int(input("enter the four digit pin"))
try:
    if pin==correctpin:
        print("unlocked")
    else:
        raise PinError('entered pin is',pin)
except PinError as e:
    print('incoreect pin',e)