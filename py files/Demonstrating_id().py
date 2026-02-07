# Demonstrating id() function with different data types
#below code shows list is mutable
# and how its id changes when elements are modified 

my_list = [1, 2, 3]
print(my_list)
print(id(my_list))
print(id(my_list[0]))  # Address of first element (1)
my_list[0] = 100
print(id(my_list[0]))  # Address of new first element (100)
print(my_list)
print(id(my_list))  # Address of the list remains the same

