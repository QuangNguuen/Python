# indexing = accessing elements of a sequence using [] (indexing operator)
#            [start : end : step]

credit_number = "012-345-678-190"

print(credit_number[0])
print(credit_number[0:4])
print(credit_number[5:]) #From index 5 to the end
print(credit_number[-1])

print(credit_number[::2]) #print every second string in the whole string
#Reverse the credit number
print(credit_number[::-1]) #step = 1



#Create a program to get the last 4 digits in the user credit number
userCreditNum = input("Enter your credit number: ")

print("Your last 4 digits in your credit number are:", userCreditNum[-4:])
