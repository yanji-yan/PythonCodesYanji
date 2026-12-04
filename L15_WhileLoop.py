# While Loop = exevute code WHILE some condition remains true

# Example 1
name = input("What is your name? ")

while name == "":  # remain in the loop if the user did not enter a name
    print("You did not enter a name")
    name = input("What is your name? ")
else:
    print(f"Hello {name}")

# Example 2

age = int(input("What is your age? "))

while age < 0:
    print("Age cannot be negative")
    age = int(input("What is your age? "))
else:
    print(f"You are {age} years old")

# Example 3

food = input("What is your favorite food? (q to quit) ")
while not food == "q": 
    print(f"{food} is a nice food")
    food = input("What is your other favorite food? (q to quit) ")
else:
    print("You have quit the program")

# Example 4

num = input("Enter a number between 1-10: ") 
while num < 1 or num > 10: 
    print(f"{num} is not between 1-10")
num = input("Enter a number between 1-10: ") 
print(f"{num} is between 1-10")