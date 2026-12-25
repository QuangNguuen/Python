# Conditional expression = one-line statement for the if-else statement
# Print or assign one of two values based on a condition
# X if condition else Y

number = 5

print("Positive" if number > 0 else "Negative")
print("Even" if number % 2 == 0 else "Odd")

##
a = 67
b = 6

max_num = a if a > b else b
min_num = a if a < b else b

print(max_num)
print(min_num)

##
age = 18

status = "Can buy alcohol" if age >= 18 else "Cannot buy alcohol"

print(status)