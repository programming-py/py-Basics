print(f"hello {1} world")
x = 22
print(f"print {x}")

#explanation: This code prints a string that includes a number and a word. The number is enclosed in
#  curly braces, which is a feature of f-strings in Python.
#f-strings are a way to format strings in Python, allowing for the inclusion of variables
#what is variable interpolation in Python?
# which allows Python to replace the placeholder with the value of the variable or expression inside the braces.
#kinds of placeholders in python 
# Variable interpolation in Python refers to the process of embedding variable values or expressions within a string.
#f-strings are a way to format strings in Python, allowing for the inclusion of variables and expressions directly within the string.
#f-strings were introduced in Python 3.6, and they provide a more readable and concise way to format strings compared to older methods 
# like the format() method 
# or the % operator.


# Basic number and string formatting
price = 49.95
quantity = 30000
name = "Laptop"

# Using f-strings (modern way)
print(f"Item: {name}, Price: ${price:.2f}, Quantity: {quantity:05d}")