# benifits fast exicution,better user experiance,save time
import time
import threading
print(threading.current_thread())   
li1=[1,2,3,4,5]
li2=['a','b','c','d']

def dispnum(li1):
    print(t1.is_alive())
    print(threading.current_thread()) 
    for i in li1:
        print(i)
        time.sleep(2)

def dispalpha(li2):
    print(threading.current_thread()) 
    for i in li2:
        print(i)
        time.sleep(1)
t1=threading.Thread(target=dispnum,args=(li1,),name="tester") #args will always send the argument as tiple || we can also give the thread names

#if we wont give , in args it will take it as integer

t2=threading.Thread(target=dispalpha,args=(li2,))



t1.start()
t1.join()   # if we use join unlit that task completed it wont move to next task
print(t1.is_alive())
t2.start()
