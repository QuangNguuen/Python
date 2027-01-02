# Collection = single "variable" used to store multiple values
# List  = [] ordered and changeable. Duplicate OK
# Set = {} unordered and immutable, but Add/Remove OK. NO duplicate
# Tuple = () ordered and unchangeable. Duplicate OK. FASTER


#Cannot use index for set
fruits = {"apple", "banana", "coconut","dragonfruit"}

print(fruits) #Unordered, will return values but might not in the same order

print("")
fruits.add("pineapple")
print(fruits)
fruits.remove("apple")
print(fruits)
fruits.pop()
print(fruits)



print('')
#No duplicate ==>
fruits = {"apple", "banana", "coconut","dragonfruit","apple"}
print(fruits)