import time
import datetime
print("rzecz1:")
time.sleep(2)
czas=time.time()  ##ilosc sekund od 1 stycznia 1970 (unix time)
czas2=time.time()
while True:
    if time.time()-czas2>5:
        break
    if time.time()-czas>1:
        print("bam")
        czas=time.time()

print("rzecz2:")
teraz=datetime.datetime.now()

print(teraz.strftime("%H:%M  %d.%m.%y"))
print(teraz.strftime("%I:%M %p %d.%B.%Y"))