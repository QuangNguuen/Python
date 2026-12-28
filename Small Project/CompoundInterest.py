initial = 0
rate = 0
time = 0

while initial <=0:
    initial = float(input("Enter the principle initial: $"))
    if initial <= 0:
        print("Principle cannot be equal or less than 0. Please try again")


while rate <= 0:
    rate = float(input("Enter the interest rate: "))
    if rate <= 0:
        print("Interest rate cannot be equal or less than 0. Please try again")


while time <= 0:
    time = int(input("Enter the time in years: "))
    if time <= 0:
        print("Time cannot be equal or less than 0. Please try again")


total = initial * (1 + rate/100)** time  #Compound once per year
#rate/100 = Convert rate into decimal


print(f"Balance after {time} year(s): ${total:.2f}")
