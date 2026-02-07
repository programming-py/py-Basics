**Q**: Explain what is a escape sequence & list all the available Escape sequences in Python & with example show how is it used?
After that do the same for C

GitHub Copilot: ### What is an Escape Sequence?

An **escape sequence** is a combination of characters that represents a special character in a string. It starts with a backslash (`\`) followed by a character. Escape sequences are used to insert characters that are illegal or difficult to type directly in a string, such as newlines, tabs, or quotes.

---

## Python Escape Sequences

**Common Escape Sequences in Python:**

| Escape Sequence | Description           | Example Output         |
|-----------------|----------------------|-----------------------|
| python            | Backslash            | `\`                   |
| `\'`            | Single quote         | `'`                   |
| `\"`            | Double quote         | `"`                   |
| `\n`            | Newline              | (line break)          |
| `\t`            | Tab                  | (tab space)           |
| `\r`            | Carriage Return      | (carriage return)     |
| `\b`            | Backspace            | (backspace)           |
| `\f`            | Form feed            | (form feed)           |
| `\a`            | Bell/alert           | (system beep)         |
| `\v`            | Vertical tab         | (vertical tab)        |
| `\ooo`          | Octal value          | (character)           |
| `\xhh`          | Hexadecimal value    | (character)           |
| `\N{name}`      | Unicode character    | (character)           |
| `\uXXXX`        | Unicode (16-bit)     | (character)           |
| `\UXXXXXXXX`    | Unicode (32-bit)     | (character)           |

**Example Usage in Python:**
````python
print("Hello\nWorld")      # Newline
print("Tab\tSpace")        # Tab
print("She said, \"Hi!\"") # Double quote
print("Backslash: \\")     # Backslash
````

---

## C Escape Sequences

**Common Escape Sequences in C:**

| Escape Sequence | Description           | Example Output         |
|-----------------|----------------------|-----------------------|
| python            | Backslash            | `\`                   |
| `\'`            | Single quote         | `'`                   |
| `\"`            | Double quote         | `"`                   |
| `\n`            | Newline              | (line break)          |
| `\t`            | Tab                  | (tab space)           |
| `\r`            | Carriage Return      | (carriage return)     |
| b            | Backspace            | (backspace)           |
| `\f`            | Form feed            | (form feed)           |
| `\a`            | Bell/alert           | (system beep)         |
| `\v`            | Vertical tab         | (vertical tab)        |
| `\ooo`          | Octal value          | (character)           |
| `\xhh`          | Hexadecimal value    | (character)           |

**Example Usage in C:**
````c
#include <stdio.h>

int main() {
    printf("Hello\nWorld");      // Newline
    printf("Tab\tSpace");        // Tab
    printf("She said, \"Hi!\""); // Double quote
    printf("Backslash: \\");     // Backslash
    return 0;
}
````

---

**Summary:**  
Escape sequences allow you to include special characters in strings in both Python and C. They are essential for formatting output and handling special characters.