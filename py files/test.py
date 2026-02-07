# Basic number and string formatting
price = 49.95
quantity = 30
name = "Laptop"

# Using f-strings (modern way)
print(f"Item: {name}, Price: ${price:.2f}, Quantity: {quantity:03d}") #03d is for Zero-padded to 3 digits


# Using str.format()
print("Item: {}, Price: ${:.2f}, Quantity: {:03d}".format(name, price, quantity))

# Using % operator (old way)
print("Item: %s, Price: $%.2f, Quantity: %03d" % (name, price, quantity))

# Integer formatting
number = 42
print(f"Binary: {number:b}")    # Binary format
print(f"Hex: {number:x}")       # Hexadecimal format
print(f"Padded: {number:05d}")  # Zero-padded to 5 digits


print("Hello\nWorld")      # Newline
print("Hello\bWorld")      # backspace delets char before it
print("Hello\rWorld")   #  # Carriage return (moves cursor to the start of the line)