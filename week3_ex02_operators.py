# Lesson 02 - Operators and Control Flow
# Question 1
x = 10
y = 5
# Add 3 to x
x += 3
#Multiply y by 2
y *= 2
# Divide x by y
result = x / y
# Question 2
a = 8
b = 4
c = 6
# Conditions 
condiction1 = a > b 
condition2 = b < c
condition3 = c <= a
# Final condition
final_condition = condition2 or (condition2 and condition3)
# Print result 
print("Final Condition:", final_condition)

# Question 3
score = 85

if score >= 80:
    print("Grade: Distinction")
elif score >= 50:
    print("Grade: Pass")
else: 
    print("Grade: Fail")