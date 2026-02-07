**Q**: explain Common data types in Python with examples

GitHub Copilot: # Common Data Types in Python

Here are the main data types in Python with examples:

## 1. Numeric Types

### Integer (int)
````python
age = 25
quantity = -10
````

### Float (float)
````python
price = 19.99
pi = 3.14159
scientific = 2.5e-4  # Scientific notation
````

### Complex
````python
complex_num = 3 + 4j
````

## 2. Sequence Types

### String (str)
````python
name = "Python"
message = 'Hello World'
multiline = """This is a
multiline string"""
````

### List
````python
fruits = ["apple", "banana", "orange"]
mixed_list = [1, "hello", 3.14, True]
````

### Tuple (immutable)
````python
coordinates = (10, 20)
rgb = (255, 128, 0)
````

## 3. Mapping Type

### Dictionary (dict)
````python
person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
````

## 4. Set Types

### Set
````python
unique_numbers = {1, 2, 3, 4, 5}
fruits_set = {"apple", "banana", "orange"}
````

### Frozen Set (immutable)
````python
frozen = frozenset([1, 2, 3])
````

## 5. Boolean Type

### Boolean (bool)
````python
is_active = True
is_valid = False
````

## 6. None Type

### None
````python
empty_value = None
````

You can check the type of any variable using the `type()` function:
````python
x = 42
print(type(x))  # Output: <class 'int'>
````

**Q**: where are all these data types used give example scenarios

GitHub Copilot: Here are common real-world scenarios where different Python data types are used:

## 1. Numeric Types
### Integer (int)
- Counting items in inventory
- User age
- Number of products
````python
inventory_count = 150
user_age = 25
total_products = 1000
````

### Float (float)
- Prices and currency
- Scientific measurements
- Temperature readings
````python
product_price = 29.99
temperature = 98.6
distance_km = 42.195
````

## 2. Sequence Types
### String (str)
- User names and passwords
- File paths
- Text processing
````python
username = "john_doe"
file_path = "C:/Documents/report.pdf"
email = "user@example.com"
````

### List
- Shopping cart items
- Task management
- Social media posts
````python
shopping_cart = ["Laptop", "Mouse", "Keyboard"]
todo_list = ["Meeting at 9", "Submit report", "Call client"]
post_likes = [123, 45, 67, 89]
````

### Tuple
- Geographic coordinates
- RGB color values
- Fixed configuration settings
````python
location = (40.7128, -74.0060)  # New York coordinates
color_rgb = (255, 128, 0)  # Orange color
screen_resolution = (1920, 1080)
````

## 3. Dictionary (dict)
- User profiles
- Configuration settings
- API responses
````python
user_profile = {
    "username": "john_doe",
    "email": "john@example.com",
    "age": 30,
    "is_active": True
}

app_settings = {
    "dark_mode": True,
    "notifications": "enabled",
    "language": "en"
}
````

## 4. Set Types
- Unique user IDs
- Removing duplicates
- Managing permissions
````python
active_user_ids = {1001, 1002, 1003, 1004}
unique_visitors = {"user1", "user2", "user3"}
user_permissions = {"read", "write", "execute"}
````

## 5. Boolean (bool)
- User authentication status
- Feature flags
- Form validation
````python
is_logged_in = True
dark_mode_enabled = False
form_is_valid = True
````

## 6. None
- Default values
- Optional parameters
- Missing data handling
````python
user_middle_name = None
optional_phone = None
deleted_post = None
````

### Real-world Application Example
Here's a simple e-commerce system using multiple data types:

````python
class EcommerceSystem:
    def __init__(self):
        # Dictionary for product catalog
        self.products = {
            "laptop": {"price": 999.99, "stock": 50},
            "mouse": {"price": 29.99, "stock": 100}
        }
        
        # List for shopping cart
        self.cart = []
        
        # Set for unique user sessions
        self.active_sessions = set()
        
        # Boolean for system status
        self.is_operational = True
        
        # Float for total sales
        self.total_sales = 0.0
        
        # None for optional delivery date
        self.next_delivery = None
````

This example shows how different data types work together in a practical application.