**Q**: how to display a int 5 times in same line seperated by a space

GitHub Copilot: You can use a for loop and the `end` parameter in the `print()` function:

````python
num = 5
for _ in range(5):
    print(num, end=' ')
````

This will output:

```
5 5 5 5 5 
```

**Q**: without loop?

GitHub Copilot: You can use string multiplication and the `join()` method:

````python
num = 5
print(' '.join([str(num)] * 5))
````

This will display:

```
5 5 5 5 5
```

**Q**: how to show strings on screen multiple times

GitHub Copilot: To show a string multiple times on the screen, you can use string multiplication or a loop. Here are two common ways:

**1. Using string multiplication:**
````python
print("hello " * 3)
````

**2. Using a loop:**
````python
for _ in range(3):
    print("hello", end=' ')
````

Both will output:
```
hello hello hello 
```