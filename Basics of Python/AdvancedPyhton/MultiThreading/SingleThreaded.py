import time
import threading
print(threading.current_thread())   
li1=[1,2,3,4,5]
li2=['a','b','c','d']

def dispnum(li1):
    for i in li1:
        print(i)
        time.sleep(1)

def dispalpha(li2):
    for i in li2:
        print(i)
        time.sleep(1)
dispnum(li1)
dispalpha(li2)