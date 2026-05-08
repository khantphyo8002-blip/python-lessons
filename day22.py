"""
age = 20
if age <= 18:
    print("Travel for free")
else:
    print("Pay for ticket")   
"""

"""
age = 36
if age <= 12:
    print("child")
elif age <= 19:
    print("Teenager")
elif age <= 35:
    print("Young adult")
else:
    print("Adult")
"""

"""
age = 70
is_member = True
if age >= 60:
    if is_member:
        print("30% Senior Discount")
    else:
        print("20% Senior discount")
else:
    print("not eligible for a senior discount")
""" 

"""
course = ["Python" , "flutter" , "WDD" , 23 , 52]
for i in course:
    print(i)
"""

"""    
for i in range(10):
    print(i)
    
for i in range(2,8):
    print(i)
    
for i in range(0,10,2):
    print(i)
"""

"""
for i in "Web Design and development":
    if i == "e" or i == "d":
        break
    print(i)    
"""

"""
numbers = [1, 3, 5, 7, 9, 11, 13]
target_num = 7
for num in numbers:
    print("check tne number" , num)    
    if num==target_num:
        print("Found the number" , target_num)
        break
"""

"""
process = ["go school" , "code and learn" , "back to home"]
for i,j in enumerate(process):
    print(i,j)
"""

"""
for i in range(1,5):
    for j in range(1,5):
        print(i,j)
print("Multiplication of six")   
"""     

"""
number = 6
max_num = 10
for i in range(number, number+1):
    for j in range(1,max_num+1):
        result = i*j
        print(i,"x" ,j ,"=" ,result)
"""

"""
for i in range(1,6):
    for j in range(1,4):
        result = i*j
        print(i,"x",j,"=",result)
    print() 
"""

#***********
"""
for i in range (1,6):
    for j in range(i):
        print("*",end="")
    print()
"""

#nested loop
"""
for i in range(2):
    print(f"Outer loop i = {i}")
    for j in range(2):
        print(f"Middle loop j = {j}")
        for k in range(2):
            print(f"Innner loop k = {k}")
"""
#**************
"""
rows = 5
for i in range(1, rows + 1):
    #space
    for j in range(rows-i):
        print(" ", end=" ")
    #star
    for k in range(2*i-1):
        print("*",end=" ")
    print()
"""

numbers = [1, 2, 3, 2, 4, 5, 3, 6, 1, 5]
seen = list()
duplicate = set()

for num in numbers:
    if num in seen:
        duplicate.add(num)
    else:
        seen.append(num)
print(f"Duplicate {list(duplicate)}")
print(f"Seen {list(seen)}")

for i in range(1,6):
    print("*")

for k in range(10):
    result = k * 2
    print("$", result)