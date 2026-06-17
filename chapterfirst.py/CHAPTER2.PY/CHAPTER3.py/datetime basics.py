import datetime
from time import strftime
x=datetime.datetime.now()#both date and time
print(x)
y=datetime.date.today() #only date
print(y)
z=datetime.datetime.now()
print(z.time()) #only time
a=datetime.datetime.now()
print(a.year)
print(a.month)
print(a.day)
print(strftime("%D:%M:%Y"))
