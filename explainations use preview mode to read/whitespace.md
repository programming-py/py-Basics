Dharmarajan10: what are whitespaces & its types & how is it handled in python & also tell how the same is handled in C

GitHub Copilot: **Whitespaces** are characters that create empty space in text, such as spaces, tabs, and newlines. They are not visible but help separate tokens in code.

### Types of Whitespaces
- **Space** (`' '`)
- **Tab** (`'\t'`)
- **Newline** (`'\n'`)
- **Carriage Return** (`'\r'`)
- **Form Feed** (`'\f'`)

---

### Handling in Python
- **Indentation:** Python uses whitespace (spaces or tabs) at the beginning of a line to define code blocks (e.g., inside functions, loops).
- **Separation:** Whitespaces separate tokens (variables, operators, etc.).
- **Ignored:** Extra spaces and tabs within a line (except indentation) are mostly ignored.
- **Example:**
    ````python
    def foo():
        print("Hello")  # Indentation is required
    ````

---

### Handling in C
- **Ignored:** Whitespaces (spaces, tabs, newlines) are generally ignored by the compiler except to separate tokens.
- **No Indentation Requirement:** Indentation is for readability only, not required by the compiler.
- **Example:**
    ````c
    int main() {
        printf("Hello\n"); // Indentation is optional
        return 0;
    }
    ````

---

**Summary:**  
- Python uses whitespace for syntax (indentation), while C uses it only to separate tokens.  
- Both languages ignore extra whitespace outside of these uses.

Dharmarajan10: Can you list all the available whitespaces & how its used?

GitHub Copilot: Here are the common whitespace characters and their typical uses:

| Character           | Escape Sequence | Unicode | Usage Example                          |
|---------------------|----------------|---------|----------------------------------------|
| Space               | `' '`          | U+0020  | Separates words/tokens                 |
| Tab                 | `'\t'`         | U+0009  | Indentation, alignment                 |
| Newline             | `'\n'`         | U+000A  | Line break (Unix, Python)              |
| Carriage Return     | `'\r'`         | U+000D  | Line break (old Mac, Windows with `\n`)|
| Form Feed           | `'\f'`         | U+000C  | Page break in text files               |
| Vertical Tab        | `'\v'`         | U+000B  | Rare, vertical alignment               |

---

### Usage in Programming

- **Space:** Separates variables, keywords, and operators.
- **Tab:** Used for indentation (Python), or alignment (C, text files).
- **Newline:** Ends a line of code or text.
- **Carriage Return:** Used with newline (`\r\n`) for Windows line endings.
- **Form Feed/Vertical Tab:** Rarely used, sometimes for formatting in old printers or text files.

---

**In Python:**  
- Indentation uses spaces or tabs.
- Newlines end statements (unless continued with `\`).
- Other whitespaces are mostly ignored except inside strings.

**In C:**  
- Whitespaces separate tokens.
- Indentation is for readability only.
- Newlines end statements, but semicolons are the true statement terminators.

Let me know if you want code examples for any of these!