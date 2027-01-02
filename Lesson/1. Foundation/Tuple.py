# Collection = single "variable" used to store multiple values
# List  = [] ordered and changeable. Duplicate OK
# Set = {} unordered and immutable, but Add/Remove OK. NO duplicate
# Tuple = () ordered and unchangeable. Duplicate OK. FASTER

#index and count available for tuple
fruits = ("apple", "banana", "coconut","dragonfruit")

print("pineapple" in fruits)

for fruit in fruits:
    print(fruit)