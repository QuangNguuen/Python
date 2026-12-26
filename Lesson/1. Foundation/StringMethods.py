
name = input("Enter your full name: ")

name = name.capitalize()  #Capitalize first letter
upper = name.upper()
lower = name.lower()

digit = name.isdigit() #When the string is only digit. Return True/False
alphabet = name.isalpha() #When the string only contain alphabet letters (no space allowed)
replace = name.replace("n","N") #Replace any n to N

count = name.count("n") #Count how many "n" in the string

length = len(name)

print(name)
print(length)
print(upper, lower)
print(digit,alphabet)
print(count,"n")
print(replace)

##
string = "one two three four five six seven two eight nine ten"

value1 = string.find("two")
value2 = string.rfind("two")#Value on the right, most closest on the right
                            #Return -1 is nothing is found
print(value1)
print(value2)




####
username = input("Enter your name: ")

if len(username) > 12:
    print("Your name cannot be longer than 12 letters")
elif username.find(" ") != -1:
    print("Your name cannot contain any space")
elif not username.isalpha():
    print("Your name can only contains letters")
else:
    print(f"Welcome,{username}")