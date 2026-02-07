**Q**: explain cooncept of Fstrings & how is it different from normal print?

GitHub Copilot: **F-strings** (formatted string literals) are a way to embed expressions inside string literals, using curly braces `{}`. Introduced in Python 3.6, you create an f-string by prefixing the string with `f` or `F`.

**Example:**
````python
name = "Alice"
age = 30
print(f"My name is {name} and I am {age} years old.")
````

**How is it different from normal print?**

- **Normal print:**  
  ```
  print("My name is", name, "and I am", age, "years old.")
  ```
  - Uses commas to separate variables and strings.
  - No formatting inside the string.

- **F-string:**  
  ```
  print(f"My name is {name} and I am {age} years old.")
  ```
  - Variables and expressions are embedded directly in the string.
  - Supports formatting (e.g., `{value:.2f}` for 2 decimal places).

**Advantages of f-strings:**
- More readable and concise.
- Easier to format numbers and expressions.
- Faster than older formatting methods.

**Summary:**  
F-strings allow inline variable and expression substitution inside strings, making code cleaner and more readable compared to concatenation 



**Q**: what are F strings in python give exammples of how its implemented?

GitHub Copilot: F-strings (formatted string literals) are a way to embed expressions inside string literals, using curly braces `{}`. They were introduced in Python 3.6 and make string formatting easier and more readable.

**Syntax:**  
Prefix the string with `f` or `F` and place expressions inside `{}`.

**Examples:**

````python
name = "Alice"
age = 30

# Basic usage
greeting = f"Hello, {name}!"
print(greeting)  # Output: Hello, Alice!

# Expressions inside f-strings
info = f"{name} will be {age + 1} next year."
print(info)  # Output: Alice will be 31 next year.

# Formatting numbers
pi = 3.14159
formatted = f"Value of pi: {pi:.2f}"
print(formatted)  # Output: Value of pi: 3.14
````

F-strings are concise, readable, and efficient for string formatting in Python.