import time
def printnum():
    for i in range(1,5):
        print(i)
def printletter():
    for ch in "abcdef":
        print(ch)
t=time.time()
printnum()
printletter()
t1=time.time()
print(t1-t)