# 52nd fuctions to variables

# def hello():
#     print("HELLO")
    
# print(hello)
# hi=hello
# print(hi)
# hi()

# say=print
# say("whoa i can't believe this works.")

# 53rd higher order functions

# def loud(text):
#     return text.upper()

# def quiet (text):
#     return text.lower()

# def hello (func):
#     text=func("hello")
#     print(text)
    
# hello (loud)
# hello (quiet)

# def divisor(x):
#     def divident(Y):
#         return Y/x
#     return divident
# divide= divisor(3)
# print(divide(18))

# 54 th lambda functions

# def double(x):
#     return x*2

# print(double(4))

# double =lambda x: x*2
# print(double(3))


# multiply = lambda x,y: x*y
# print(multiply(8,9))

# add= lambda c,u,j: c+u+j
# print(add(44,78,9))

# fullname=lambda firstname,lastname:firstname+" "+lastname
# print(fullname("john","smith"))

# age =lambda age: True if age>=18 else False
# print(age(20))
# print(age(16))


# 55th sort in python

# students=["sarah","samuel","peter","martha","james"]

# students.sort(reverse=True)
# for i in students:
#     print (i)

#  tuples do not have sort function

# student=("sarah","samuel","peter","martha","james")
# sortedstudent=sorted(student,reverse=True)
# for i in sortedstudent:
#     print(i)

    
# students2=[("sarah",21,'a'),
#            ("samuel",19,'b'),
#            ("peter",22,'c'),
#            ("martha",20,'d'),
#            ("james",18,'e')]  
# age=lambda age:age[1]
# grade=lambda grade:grade[2]
# students2.sort(reverse=True,key=grade)
# for i in students2:
#     print(i)
    
# tuple of tuples
# students3=(("sarah",21,'a'),
#            ("samuel",19,'b'),
#            ("peter",22,'c'),
#            ("martha",20,'d'),
#            ("james",18,'e'))

# sortedlist=sorted(students3,key=lambda x:x[1])
# for i in sortedlist:
#     print(i)

# 56th map function

# # map(function,iterable) #syntax for map function

# store=[("shirt",20.00),
#        ("pants",25.00),
#        ("jacket",50.00),
#        ("socks",10.00)]
# euros=lambda data:(data[0],data[1]*0.85)
# dollars=lambda data:(data[0],data[1]/0.85)

# store_euros=list(map(euros,store))
# store_dollars=list(map(dollars,store_euros))

# for i in store_dollars:
#     print(i)
# for i in store_euros:
#     print(i)

# 57th filter function

# # filter(function,iterable) #syntax for filter function

friend=[("rachel",21),
        ("monica",19),  
        ("phoebe",25),
        ("ross",30),
        ("chandler",18),
        ("joey",17)]

age=lambda data:data[1]>=18
adults=list(filter(age,friend))

for i in adults:
    print(i)
print(sorted(adults,key=lambda x:x[1]))
    
