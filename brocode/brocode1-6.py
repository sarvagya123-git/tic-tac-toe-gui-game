# 2nd variables

print("hello")
name =" sarvagya"
print("hello" +name)
print(type(name))
first_name="sarvagya"
last_name ="jain"
full_name = first_name +" "+last_name
print(full_name)
age = 44
age = age+ 1
print(age)
age += 1#add and assign operator
print(age)
# type casting
print("your age is"+str(age))
height = 48.83
print(height)
print(type (height))
print("my height is " +str(height))
man=True
print(man)
print(type(man))
print("Are you a man : "+str(man))


#3rd

#  multiple assignment
name,age,charm="sid",44,True
print(name)
print(age)
print(charm)
s=a=j=k=77
print(s)
print(a)
print(j)
print(k)


#4th different operations on a string

name="bro Code "
print(name)
print(len(name))
print(name.find('c'))
print(name.capitalize())
print(name.upper())
print(name.lower())
print(name.isdigit())
# 
print(name.isalpha())# false beccause it contains a space
print(name.count("o"))
print(name.replace("o","a"))
print(name*3)


#5th
#type casting

x=2
g=43.43
h='999'
print(str(x))
print(type((str(x))))
print(int(g))
print(float(h))


#6th taking input

name=input("What is your name : ")
age = int(input("How old are you :"))
height=float(input("How tall ae you :"))

age =age+1
print(age)
print("hello "+name)
print("You are "+str(age)+"years old.")
print("You are "+str(height)+"cm tall.")
