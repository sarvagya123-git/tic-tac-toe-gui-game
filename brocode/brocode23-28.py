# 23rd keyword arguments

# def hello (fname,mname,lname):
#     print("hello" +" "+fname+" "+mname+" "+lname)

# hello(lname="jain",fname="sir",mname="coder")

# 24th  nested function calls

# num = input("Enter a whole positive no.: ")
# num = float(num)
# num = abs(num)
# num = round(num)
# print(num)

# print(round(abs(float(input("Enter a whole positive number: ")))))

# 25th vaiable scopes

# name="jain"
# def display_name():
#     name="coder"
#     print(name)

# print(name)
# display_name()

# python uses LEGB for variables
# L = Local,   E =Enclosing,    G = Global,    B = Built in 

# 26th arguments(args)

# def add (*stuff):
#     sum=0
#     stuff=list(stuff)
#     for i in stuff:
#         sum+= i
#     return sum

    

# print(add(39,39,191,46))
# print(add(48,95,39,859,38))

# 27th keyword arguments(kwargs)

# def hi(**kwargs):
#     print("hello "+ kwargs['fn']+kwargs['mn']+kwargs['ln'])
#     print("hello",end=" ")
#     for ke,value in kwargs.items():
#         print(value,end=" ")
    
# hi(title="mr.",ln="jain",fn="coder",mn=" ")

# 28th string format

# animal = "cow"
# item ="moon"

# print("The "+animal+" jumped over the "+item)
# print("The {} jumped over the {}".format(animal,item))
# print("The {1} jumped over the {0}".format(item,animal))#positional arguments
# print("The {} jumped over the {}".format(item,animal))#positional arguments
# print("The {animal} jumped over the {item}".format(animal="cow",item="moon"))#keyword arguments
# print("The {animal} jumped over the {animal}".format(animal="cow",item="moon"))#keyword arguments
# print("The {item} jumped over the {item}".format(animal="cow",item="moon"))#keyword arguments

# text ="The {} jumped over the {}"
# print(text.format(animal,item))
# name= "sarvagya jain"
# # print(" Hello my name is {}".format(name))
# print(" Hello my name is {:14}. Nice to meet you".format(name))
# print(" Hello my name is {:<19}. Nice to meet you".format(name))# left align
# print(" Hello my name is {:>19}. Nice to meet you".format(name))# right align
# print(" Hello my name is {:^19}. Nice to meet you".format(name))# centre align

# number = 3.14159
# number2 =1000

# print("The number pi is {:.3f}".format(number))
# print("The number pi is {:.2f}".format(number))
# print("The number pi is {:,}".format(number2))
# print("The number pi is {:b}".format(number2))
# print("The number pi is {:o}".format(number2))
# print("The number pi is {:x}".format(number2))
# print("The number pi is {:E}".format(number2))