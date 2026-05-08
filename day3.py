"""
count = 1
while count<5:
    print("This is while loop sample",count)
    count = count +1
print("complete")
"""

"""
count = 10
while count > 5:
    print("This is while loop sample",count)
    count = count -1
print("complete")
"""

"""
i = 1
while i <= 10:
    if i == 5:
        break
    print("thie is while loop & break",i)
    i+=1
"""
"""
i = 1
while i <= 10:
    i+=1
    if i == 5:
        continue
    print("thie is while loop & break",i)
"""
 
"""   
fruits = ["apple", "banana", "cherry", "kiwi", "blueberry"]
index = 0
while index < len(fruits):
    current_fruit = fruits[index]
    print("Fruit:",current_fruit)
    index +=1 
"""

#simple functioin
"""
def hello():
    print("hello worid")
    
hello()
"""

#parameter & argument function
"""
def getname(name):
    print(name)

getname("Mg Mg")
"""

"""
def add(a , b):
    print(a + b)
add(10 , 20)
"""

#return function

"""
def hello():
    return "Hello World"
print(hello())
"""

"""
def evenOdd(x:int):
    if(x % 2 == 0):
        return "Even"
    else:
        return "Odd"

print(evenOdd(20))
print(evenOdd(15))
"""

"""
def login(username, password):
    correctuser = "admin"
    correctpass = "admin123"
    
    if username==correctuser and password==correctpass:
        print("Login Successful")
        return True
    else:
        print("Login fail")
        return False
login("admin","admin123")
"""
"""
def getname():
    name = "mg mg"
    print(name)
getname() 

def kyaw():
    print(name)
kyaw()
"""

"""
name = "Mg Mg"
def getname():
    print(name)
getname()

def kyaw():
    print(name)
kyaw()
"""

"""
def getname():
    global name
    name = "mgmg"
    print(name)
getname()

def kyaw():
    print(name)
kyaw()
"""

#lamda function
"""
mgmg = lambda a , b : a + b
print(mgmg(10 , 20))
"""

"""
calculate = lambda x , y : (x + y)-(x * y)
result = calculate(10 , 5)
print(result)
"""

#filter() function
"""
ages = [5, 12, 17, 18, 24, 32]
def myfunc(x):
    if x < 18:
        return False
    else:
        return True
adults = filter(myfunc, ages)
for x in adults:
    print(x)
"""
#map() function
"""
name = ["mg mg" , "aung aung" , "mya mya"]
uppercase_name = list(map(str.upper,name))
print(uppercase_name)
"""

"""
names = ["Alic", "Bob", "Charile", "David", "frank"]
filterd_names = list(filter(lambda name: len(name)>4, names))
print(filterd_names)
"""

numbers = [1,2,3,4,5]
modified_numbers = list(map(lambda x : x * x + 10 , numbers))
print(modified_numbers)