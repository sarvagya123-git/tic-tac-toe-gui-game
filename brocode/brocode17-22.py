# 17th tuples in python

# std=("jain",3,33,3,"male")
# print(std.count(3))
# print(std.index("male"))

# for i in std:
#     print(i)

# if "male" in std:
#     print ("he is male")


# 18th set in pyhton

# utensils={"fork","spoon", "knife", "knife", "knife", "knife"}
# dishes={"bowl","plate","cup"}
# utensils.add("cooker")
# utensils.remove("fork")

# dinner_table=utensils.union(dishes)

# utensils.clear()
# utensils.update(dishes)

# print(dinner_table)
# for i in utensils:
#     print(i)
    
# print(dinner_table.difference(dishes))
# print(dinner_table.intersection(dishes))

# 19th dictionaries  in python

# capitals={"usa":"washington dc",
#           "india":"new delhi",
#           "china":"beijing",
#           "russia":"moscow"}

# print(capitals["russia"])

# print(capitals.get("germany"))
# print(capitals.keys())
# print(capitals.values())
# print(capitals.items())

# capitals.update({"germany":"berlin"})
# capitals.update({"usa":"los vegas"})
# capitals.pop("china")
# capitals.clear()

# for key,value in capitals.items():
#     print(key,value)


# 20th indexing in python( index operator =[] )

# name = "jain JAin"

# # if (name[0].islower()):
# #   name= name.capitalize()
  
# first_name=name[:4].upper()
# last_name= name[5:].lower()
# lastchar=name[-1]
  
# print(name)
# print(first_name)
# print(last_name)
# print(lastchar)


# 21st fuctions in python.

# def hello(fname,lname,age):
#   print('hello!'+lname)
#   print(fname + " have a nice day.")
#   print("you are"+ str(age)+"years old")

# hello("morning","jain",77)
# hello("dude","coder ",55)


# # 22nd return statements in python

# def multiply(num1,num2):
#   result=num1*num2
#   return result
# a=multiply(3,4)
# print(a)
