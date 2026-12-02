# indexing = accessing elements of a sequence using [] (indexing operator)
# [start : end : step] = slicing operator

credit_number = "1234-5678-9876-5432"

print (credit_number[0]) # 1
print(credit_number[0:4]) # 1234
print(credit_number[5:9]) # 5678
print(credit_number[1:]) # no end python will print everything from the start index to the end of the string
print(credit_number[-1]) # 2 last character
print(credit_number[-4:-1]) # 543 last three characters
print(credit_number[::2]) # 13457902 step by 2 will only prinbt 2nd characters
print(credit_number[::-1]) # 2345-6789-8765-4321 reverse the string
print(credit_number[::-2]) # 246-86-64 step by 2 will only print every second character in reverse