'''def greetings(name):
    print("welcome",name)'''

'''a=int(input("a value"))
b=int(input("b value"))
print("the sum is:",a+b)'''

'''details={"idnos":[1,2,3],"names":["naga","hari","maha"],"marks":[10,20,30]}'''

'''if __name__=="__main__":  #this is used to run the progrm in this file.without any module.
    a=[10,20,30,40,50]        #for module we can run by only using "import" keyword.in another file. 
    a.append("code")
    a.extend("code")
    print(a)'''

'''def dummy():
    if __name__=="__main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()'''

#math module ->it is used for calculations
'''import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,3))
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.ceil(6.9)) #it prints the nearest high value
print(math.ceil(0.3))
print(math.floor(3.5))#it prints the base value
print(math.factorial(5))'''

#from keyword  -> to call multiple methods at a time.
'''from math import pi,log,sin,factorial
print(pi)
print(sin(60))
print(log(50))
print(factorial(8))'''

#sys(system) module
'''import sys
print(sys.path)
for i in sys.path:
    print(i)
print(sys.version)'''

#os(operating system) module
'''import os
print(os.path)
print(os.getcwd())
#print(os.listdir())
#print(os.mkdir("june24"))
print(os.chdir("C:\\Users\\HP\\Downloads"))
print(os.listdir())'''

#random module->to generate random number in python,randint function is used this function is defined in random module.
#python defines a set of functions that are used to generete to manipulate random numbers through the random module.
'''import random
a=random.sample(range(10,40),5)
print(a)'''

#randint()
'''import random
a=random.randint(20,50)
print(a)'''

#choice()
'''import random
a=[10,20,30,40,50]
b=random.choice(a)
print(b)'''

#task on random module-> dice(ludo)
'''import random
while True:
    print("enter the roll of dice")
    b=random.randint(1,6)
    print(b)
    options=int(input("options:1 2"))
    if options==1:
        print("yes")
        continue
    elif options==2:
        print("no")
        break
    else:
        print("invalid option")'''

#calendar module
'''import calendar
year=2026
month=6
print(calendar.month(year,month))''' #here calendar is a "module".and month is an "attribute".

'''import calendar
year=2026
print(calendar.calendar(year))'''

'''import calendar
year=int(input("enter the year"))
month=int(input("enter the month"))
print(calendar.month(year,month))'''

#date & time
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''


'''import time
a=time.time()
print(a) #epoch time

b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"current time is {b.tm_hour}-{b.tm_min}-{b.tm_sec}")
print(f"current  number of day is {b.tm_wday}")
print(f"current number of day in year  is {b.tm_yday}-{b.tm_isdst}")'''

#code to print random numbers between "0 to 9" 1 by 1 with time limit "2 sec". 
'''import random
import time
for i in range(10):
    a=random.randint(0,9)
    print(a)
    time.sleep(2)'''

#Error Handling
#1)Syntax Error ->Compile error
#2)Runtime error ->during execution time
#3)Logical error ->error in logic(it can't be visible)

#syntax error
'''for i in range(10):
print(i)'''

#run_time error
'''a=4
b=0
print(a//b)'''

#logical error
'''a=10
if a<5:
    print("true")'''

#Exception Handling ->is a programming mechanism used to respond to errors durind code execution without crashing the program.
#1)try ->Instructions from which we are expecting the exceptions.
#2)except ->exception is raised in try block.it will be handle by this block.
#3)else ->optional(no exceptions)
#4)finally ->(always)

'''while True:
    try:
        a=int(input("enter a value"))
        b=int(input("enter b value"))
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends....")'''

#regex(regular expressions) ->regex are powerful tools(module) embedded in python which is mainly used to find a pattern with in a given string or satements
#or  files and we mainly use it for text manipulation.
'''a="codegnan is in vja"
print(a)'''

'''a="codegnan\nis\tin\nvja"
print(a)'''

#rstring(raw string)->original data(un-modified data)
'''a=r"codegnan\nis\tin\nvja"
print(a)'''

#compile(),search(),findall(),split(),sub() 
#sequence characters
#\w ->it matches alphanumeric
#\W ->it matches non-alphanumeric
#\d ->it matches any digit
#\D ->it matches non-digit
#\s ->it matches white spaces(removes white spaces)
#\S ->it matches non_white spaces(create white spaces)

#compile()
'''import re #regex
a="code map maths cash money cup monkey cap mug"'''
'''b=re.compile(r"m\w\w\w\w")
print(b)'''

#search()  #it will prints only one word
'''c=b.search(a)
print(c)'''

'''c=re.search(r"m\w+",a)
print(c)'''

#findall()
'''d=re.findall(r"m\w+",a)
print(d)'''

'''d=re.findall(r"c\w+",a)
print(d)'''

#split()
'''b=re.split(r"m",a)
print(b)'''

'''c=re.split(r"\s",a)
print(c)'''

'''c=re.split(r"\S",a)
print(c)'''

#sub()
'''b=re.sub(r"m","b",a)
print(b)'''

'''import re
a="code 35 year 2026 month 06"
b=re.findall(r"\d+",a)
print(b)'''






            








         
