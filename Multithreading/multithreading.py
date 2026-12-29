import time
import threading
def printnum():
    for i in range(1,5):
        time.sleep(2)
        print(i)
def printletter():
    for ch in "abcdef":
        time.sleep(2)
        print(ch)
t=time.time()

##while t1 sleeps t2 executes ----->multithreading
t1=threading.Thread(target=printnum)
t2=threading.Thread(target=printletter)
t1.start()
t2.start()

t1.join()
t2.join()

##join makes last thread to wait until t1 and t2 are completed
print(time.time()-t)