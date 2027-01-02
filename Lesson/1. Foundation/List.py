# Collection = single "variable" used to store multiple values
# List  = [] ordered and changeable. Duplicate OK
# Set = {} unordered and immutable, but Add/Remove OK. NO duplicate
# Tuple = () ordered and unchangeable. Duplicate OK. FASTER


fruits = ["apple", "banana", "coconut","dragonfruit"]

print(fruits[::2])

for fruit in fruits:
    print(fruit)

print("")
print("Check True/False")
print("apple" in fruits)
print("strawberry" in fruits)

print("")
fruits.append("pineapple")
fruits.remove("apple")
print(fruits)

print("")
fruits.insert(0,"pineapple") #index first, then the item
print(fruits)

print("")
fruits.sort()
print(fruits)
fruits.reverse()  #Reverse based on the given lists
print(fruits)

# Collection = single "variable" used to store multiple values
# List  = [] ordered and changeable. Duplicate OK
# Set = {} unordered and immutable, but Add/Remove OK. NO duplicate
# Tuple = () ordered and unchangeable. Duplicate OK. FASTER


fruits = ["apple", "banana", "coconut","dragonfruit"]

print(fruits[::2])

for fruit in fruits:
    print(fruit)

print("")
print("Check True/False")
print("apple" in fruits)
print("strawberry" in fruits)

print("")
fruits.append("pineapple")
fruits.remove("apple")
print(fruits)

print("")
fruits.insert(0,"apple") #index first, then the item
print(fruits)

print("")
print(fruits.sort())
print(fruits.reverse())

# Collection = single "variable" used to store multiple values
# List  = [] ordered and changeable. Duplicate OK
# Set = {} unordered and immutable, but Add/Remove OK. NO duplicate
# Tuple = () ordered and unchangeable. Duplicate OK. FASTER


fruits = ["apple", "banana", "coconut","dragonfruit"]

print(fruits[::2])

for fruit in fruits:
    print(fruit)

print("")
print("Check True/False")
print("apple" in fruits)
print("strawberry" in fruits)

print("")
fruits.append("pineapple")
fruits.remove("apple")
print(fruits)

print("")
fruits.insert(0,"apple") #index first, then the item
print(fruits)

print("")
print(fruits.sort())
print(fruits.reverse())

print("")
print(fruits.index("dragonfruit"))
print(fruits.count("banana"))

