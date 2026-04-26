# Question 1: Creating and Modifying Lists
# Create list
fruits = ["apple", "banana", "orange"]
# Add fruit to end 
fruits.append("grape")
# Insert fruit at beginning
fruits.insert(0, "mango")
# Remove a fruit
fruits.remove("banana")
# Print list
print("Fruits list:", fruits)
# Question 2: List Operations
# Create list 1 to 5
numbers = [1, 2, 3, 4, 5]
# New list with squares
squares_numbers = [num ** 2 for num in numbers]
# Sum and average
total = sum(numbers)
average = total / len(numbers)
# Print the results
print(f"Original: {numbers}, Squared: {squares_numbers}")
print(f"Sum: {total}, Average: {average}")
# Question 3: Creating and Modifyiing Dictionaries
# Create a dictionary of countries and their capitals
capitals = {"South Africa": "Pretoria", "France": "Paris", "Japan": "Tokyo"}
# Add a new country-capital pair
capitals["Brazil"] = "Brasilia"
# Update the capital of an existing country
capitals["South Africa"] = "Cape Town" # Updating to one of the capitals
# Remove a country-capital pair
del capitals["France"]
# Print the modified dictionary 
print("Modified Capitals:", capitals)
# Question 4: Dictionary Operations
# Create a dictionary of fruits of fruit colors
fruit_colors = {"apple": "red", "banana": "yellow", "grapes": "purple"}
# Print all the fruits (keys)
print("Fruits:", list(fruit_colors.keys()))
# Print all the colors (values)
for fruit, color in fruit_colors.items():
    print(f" The {fruit} is {color}.")
# Check if a fruit is in the dictionaty
search_fruit = "banana" 
if search_fruit in fruit_colors:
    print(f"The color of {search_fruit} is {fruit_colors[search_fruit]}.")
else:
    print(f"{search_fruit} is not in the dictionary.")