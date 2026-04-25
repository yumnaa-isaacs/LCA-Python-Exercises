# Question 1: Using a for loop with a list
fruits = ["apple", "banana", "orange", "grape"]

for fruit in fruits:
    print(fruit)
# Question 2: Using a while loop for countdown
count = 5
while count >= 1:
    print(count)
    count -= 1
# Question 4: Using the random module
import random
colors = ["red", "blue", "green", "yellow", "purple"]
for i in range(3):
    print(random.choice(colors))
# Question 5: Creating and using a custom module
import math_operations 
# Example usage of module functions
print(math_operations.add(10, 5))
print(math_operations.subtract(10, 5))
print(math_operations.multiply(10, 5))
print(math_operations.divide(10, 5))
# Using calculator using while loop
while True:
    num1 = float(input("Enter first number:"))
    num2 = float(input("Enter second number:"))
    op = input("Choose operation (+, -, *, /) or 'q' to quit:")
    if op == 'q':
        print("Calculator closed.")
        break
    if op == '+':
        print("Result:",
math_operations.add(num1, num2))
    elif op == '-':
        print("Result:", math_operations.subtract(num1,num2))
    elif op == "*":
        print("Result:", math_operations.muliply(num1, num2))
    elif op == "/":
        print("Result:", math_operations.divide(num1, num2))
    else:
        print("Invalid operation")