print("enter   a  number:")
num = input()  # input() function takes input from the user
print("You entered:", num)  # print the input value
# input() function returns a string, so if you want to use it as a number, you need to convert it to an integer or floatls

age = f"your age is {num}"
print(age)  # print the formatted string with the user's input


class_section = f"your class is 7{input("Enter section: ")}"
print(class_section)  # print the formatted string with the user's input for section
#The input function can take any type of input, but it will always return a string.    
type_of_input = type(num)

print("The type of input is:", type_of_input)
#exlplanation: type() function returns the type of the variable passed to it
# The input function can take any type of input, but it will always return a string. 
#           
#