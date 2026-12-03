# Format specifiers = {:flags} format a value based on what flag are inserted

# .(number)f =- round to that many decimal places (fixed point)
price1 = 67
print(f"The price is {price1:.2f}") # The price is 67.00 

# .(number)% = round to that many decimal places and convert to percentage
price2 = 0.56
print(f"The price is {price2:.2%}") # The price is 56.00%

# :number = format a number with commas as thousands separators/ allocate that many spaces for the value\
price3 = 10000
print(f"The price is {price3:10}") # The price is      10000 it will make spaces

# :03 = allocate and zero that many spaces and fill with zeros
price4 = 5
print(f"The price is {price4:03}") # The price is 005

# :< = left align the value in the allocated space
price5 = 100
print(f"The price is {price5:<10}") # The price is 100

# :> = right align the value in the allocated space
price6 = 1436
print(f"The price is {price6:>10}") # The price is       1436

# :^ = center align the value in the allocated space
price7 = 132
print(f"The price is {price7:^10}") # The price is    132

# :b = convert to binary
price8 = 10
print(f"The price is {price8:b}") # The price is 1010

# :o = convert to octal
price9 = 50
print(f"The price is {price9:o}") # The price is 62

# :x = convert to hexadecimal
price10 = 255
print(f"The price is {price10:x}") # The price is ff

# : + = add a plus sign to positive numbers
price11 = 132
print(f"The price is {price11:+}") # The price is +132

# := = place sign to leftmost position of the number
price12 = -132
print(f"The price is {price12:=+10}") # The price is -      132

# : = insert a space before positive numbers and a minus sign before negative numbers
price13 = 132
print(f"The price is {price13: }") # The price is  132

# :, = comma separator
price14 = 1000000
print(f"The price is {price14:,}") # The price is 1,000,000
