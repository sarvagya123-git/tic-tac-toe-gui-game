# 29th random numbers

# import random

# x = random.randint(1,6)
# y =random.random()
# li1= ['rock' ,'paper' ,'scissors']
# z = random.choice(li1)

# cards = [1,2,3,4,5,6,7,8,9,'j','q','k','a']
# random.shuffle(cards)

# print(cards)

# 30th exception handling

# try:
    
#     numerator = int(input("Enter a number to divide :"))
#     denominator = int(input("Enter a number to divide by :"))
#     result = numerator/denominator
# except ZeroDivisionError as E:
#     print(E)
#     print("You can't divide by zero.")
# except ValueError as E:
#     print(E)
#     print("Enter only numbers please.")
# except Exception as E:
#     print(E)
#     print("something went wrong :(")
# else:
#     print(result)
# finally:
#     print("This will always execute.")
    
# 31st file detection

# import os 

# path = "C:\\Users\\sarva\\OneDrive\\Desktop\\c++"

# if os.path.exists(path):
#     print("That location exists.")
#     if os.path.isfile(path):
#         print("That is a file.")
#     elif os.path.isdir(path):
#         print("That is a directory.")
        
# else:
#     print("That location do not exists")

# 32nd read a file

# try:
    
#     with open('hi.txt') as file:
#         print(file.read())
        
# except FileNotFoundError:
#     print("That file not found :(")
    
# 33rd write a file

# t1="\nthis is appended"
# text = "\n oh i have written this through code"
# with open('hi.txt','w') as file:
#     file.write(text)
# with open('hi.txt','a') as file:
#     file.write(t1)

# 34th copy a file

# import shutil

# shutil.copyfile("hi.txt","copy.txt")
# # shutil.copy("hi.txt","copy.txt")
# # shutil.copy2("hi.txt","copy.txt")

# 35th move a file

# import os

# source= "folder "
# destination="C:\\Users\\sarva\\OneDrive\\Desktop\\folder"

# try:
#     if os.path.exists(destination):
#         print("There is already a file there.")
#     else:
#         os.replace(source,destination)
#         print(source+" was moved")
# except FileNotFoundError:
#     print(source+" was not found")

# 36th delete a file 

# import os 
# import shutil

# path="copy.txt"
# try:
#     os.remove(path)
#     # os.rmdir(path) # will  delete an empty directory\
#     ### dangerrous to use    # shutil.rmtree(path) #to delete a non empty folder
# except FileNotFoundError:
#     print ("That file do not exist")
# except PermissionError :
#     print(" you do not have permission to delete it")
# except OSError:
#     print("You connot delete it usind that fuction use shutil module ") # deleting a non empty folder or directory
# else:
#     print(path+" was deleted")
