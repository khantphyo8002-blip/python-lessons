"""
tup1 = ()
print(tup1)

tup2 = ("WDD" , "Fultter" , "Python")
print(tup2)

tup3 = (1 , 3 , 5 , 7 , 9)
print(tup3[2])
"""

"""tup1 = ("R" , "Python" , "Java" , "PHP" , "C#" , "Dart" , 34, 50, 70)
print(tup1[2:4])"""

#tup2 = tup1[2] = 3
#print(tup2)

"""
ab = ["12" , "3" , 3]
print(ab[1]*3)

bc = ab[1] = 2
print(bc)
print(ab)
"""

"""
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.index(5)
print(x)
"""

"""
fruit = {"banana" , "apple" , "orange"}
#fruit.add("mango")
#tropical = {"kiwi" , "pineapple"}
fruit.update(['mango'])

print(fruit)
"""

"""
d = {}
print(d)

d = { 1:"Flutter" , 2:"Python" , 3:"WDD" , "name":"Courses"}
print(d)
print(d[2])
print(d["name"])
print(d.get(3))
print(d.keys())
"""

thisdist = {
        "brand" : "Ford" , 
        "model" : "Mustang" , 
        "year" : 1998
    }
thisdist.update({"color": "red"})
print(thisdist)

myfamily = {
    "child1" : {
        "name" : "Emil",
        "year" : 2004
    },
    "child2" : {
        "name" : "Tobias",
        "year" : 2007
    },
     "child3" : {
        "name" : "linus",
        "year" : 2011
    }
}
myfamily["child1"]["name"]="mgmg"
print(myfamily)
print(myfamily["child1"])
print(myfamily["child1"]["name"])