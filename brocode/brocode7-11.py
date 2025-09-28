#7th math functions

# import math
# pi= -3.14
# x=3
# y=390
# z=92

# print(round(pi))
# print(math.ceil(pi))
# print(math.floor(pi))
# print(abs(pi))
# print(pow(pi,2))
# print(math.sqrt(z))
# print(max(x,y,z))
# print(min(x,y,z))


# 8th string slicing

# name="bro code"
# first_name=name[0:3]
# last_name=name[4:]
# stepping=name[::2]
# reverse=name[::-1]
# print(reverse)
# print(stepping)
# print (first_name)
# print (last_name)

# website2="http://likdin.com"
# website="http://google.com"
# slice=slice(7,-4)
# print(website2[slice])
# print(website[slice])

#9th if statements

# age=int(input("how old are you :"))
# if age==100:
#     print("you are a century old.")
# elif age>=18:
#     print("You are eligible for voting.")

# elif age<0:
#     print("you have not been born.")
# else:
#     print("you are a child.")


#10 logiccal operators

# temp= int(input("What is the temperature :"))

# if not(temp>=0 and temp<=30):
#     print("the temperature is bad today !")
#     print("stay inside")
     
# elif not(temp<0 or temp>30):
#     print("the temperature is good today!")
#     print("go outside!")


#11th while loops 

name = ""
while len(name)==0:
    name=input("Enter your name :")

print("hello "+name)  
  #2nd way to use 
name = None
while not name:
    name=input("Enter your name :")

print("hello "+name)    