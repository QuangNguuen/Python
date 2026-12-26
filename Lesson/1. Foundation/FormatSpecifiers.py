# Format specifiers = {value:flags} format a value based on what
#                     flags are inserted


price_1 = 56.6767676767
price_2 = 57.20
price_3 = 1000000000000

print(f"Your rounded up price: ${price_1:.2f}") #f stands for float number

print(f"Your rounded up price: ${price_2:10}") #Each value now has 10 spaces to display the output
print(f"Your rounded up price: ${price_2:010}") #Fill the gap with 0
print(f"Your rounded up price: ${price_2:<10}") #Left justified, with the remaining gaps on the right side
print(f"Your rounded up price: ${price_2:>10}") #Right justified, with the remaining gaps on the left side
print(f"Your rounded up price: ${price_2:^10}") #Centered
print(f"Your rounded up price: ${price_2:+}") #Positive sign for positive number
print(f"Your rounded up price: ${price_2: }") #Same with positive but without the sign

print(f"Your net worth is: ${price_3:,}")
print(f"Your net worth is: ${price_3: ,.2f}")
print(f"Your net worth is: ${price_3:+,.2f}")
