# Question 1: Basic Function
# Define function
def greet ():
    print("Hello, world!")
# Call function
greet()

# Question 2: Function with Parameters
# Define function
def personalised_greeting(name):
    print("Hello, " + name + "!")
# Call function
personalised_greeting("Yumnaa")

# Question 3: Function with Return Value
# Define function
def square(number):
    return number * number
# Call function and print result
result = square(5)
print("Square of 5:", result)

# Question 4: Function with Multiple Parameters
# Define function
def rectangle_area(length, width):
    return length * width
# Call function and print result
result = rectangle_area(4, 5)
print("Area of rectangle:", result)

# Question 5: Using a Function as an Argument
# Define function
def apply_operation(func, number):
    return func(number)
# Define double function
def double(number):
    return number * 2
# Use apply_operation with double 
result1 = apply_operation(double, 7)
print("Double of 7:", result1)
def square(number):
    return number * number
# Use apply_operation with square
result2 = apply_operation(square, 3)
print("Square of 3:", result2)