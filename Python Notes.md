# Python for Beginners: Complete Study Notes

December 3, 2026 · @Mohammad Ali Hasan

## How to Use These Notes

These notes teach Python from zero in 24 chapters: read a chapter, run every example yourself, then try that chapter's exercises in Chapter 23.

Every chapter has the same shape: a plain-English explanation, short examples with their output, a **Remember** line with the one idea to keep, and a **Watch out** line where beginners usually slip. In code blocks, a comment like `# Output: 5` shows what the line prints.

**A four-week study plan**

| Week | Chapters | Goal for the end of the week |
| --- | --- | --- |
| 1 | 1–8 | Write small programs that calculate, format text and read input |
| 2 | 9–12 | Make decisions, repeat work, and store data in lists and tuples |
| 3 | 13–17 | Use sets and dictionaries, write comprehensions, and build your own functions |
| 4 | 18–22 | Use modules, handle errors, read and write files, and write a small class |

Chapters 23 and 24 (exercises and the cheat sheet) are for practice and quick review at any point.

**Four habits that make learning faster**

1. Type the code instead of pasting it. Your fingers learn syntax your eyes skip.
2. Predict the output before you run a cell, then check yourself.
3. Change one thing and see what breaks. Errors are information, not failure.
4. Read an error message from the bottom up: the last line names the problem, the lines above show where.

## 1. What Is Python and How Do You Run It?

Python is a general-purpose programming language built to be easy to read, which is why it is a common first language. It is used for automation, web apps, data analysis, science and AI.

**Four ideas that describe Python**

- **Interpreted:** a program called the interpreter reads your code and runs it line by line. You do not compile it first.
- **Dynamically typed:** you never declare a variable's type. Python works it out from the value.
- **Readable by design:** indentation (spaces at the start of a line) marks blocks of code, instead of curly braces.
- **Batteries included:** the standard library ships with tools for math, dates, files, random numbers and much more.

**Which version should you use?** The newest release on python.org is Python 3.15.2 (October 25, 2026). The 3.15 and 3.14 lines get bug fixes, 3.13, 3.12 and 3.11 get security fixes only, and 3.10 has reached end of life ([python.org downloads](https://www.python.org/downloads/)). Your notebooks run on 3.13.7. Everything in these notes works on any current version (3.10 or newer), and chapters flag the few features that need a specific version.

**Four ways to run Python**

| Way | How you start it | Best for |
| --- | --- | --- |
| Interactive shell (REPL) | type `python` in a terminal | testing one line quickly |
| Script | save `hello.py`, then run `python hello.py` | real programs you keep |
| Jupyter notebook | run a cell with Shift+Enter | learning, because notes and code sit together |
| Editor or IDE | VS Code, PyCharm | larger projects |

Your first program:

```python
print("Hello, World!")   # Output: Hello, World!
```

To see which version you have, run `python --version` in a terminal.

**How a Jupyter notebook works.** A notebook is a list of cells. Markdown cells hold notes and code cells hold Python. The number beside a code cell, such as `In [26]`, shows the order in which cells ran.

All code cells share one memory. A variable created in cell 5 still exists in cell 9, so a cell can behave differently depending on what you ran before it. Chapter 22 shows a real example from your basics06 notebook.

**Remember:** Python reads your file from top to bottom and runs one statement at a time.

**Watch out:** Python is case-sensitive. `print("hi")` works but `Print("hi")` is a `NameError`.

## 2. Statements, print(), Comments and Indentation

A computer program is a list of instructions that run in order. Each instruction is called a **statement**.

```python
print("Hello World!")
print("Have a good day.")
print("Learning Python is fun!")
# Output (3 lines):
# Hello World!
# Have a good day.
# Learning Python is fun!
```

**One statement per line.** Semicolons are optional. You can put several statements on one line with `;`, but it is hard to read, so avoid it.

```python
print("Hello"); print("How are you?"); print("Bye bye!")   # works, but not good style
# print("Python is fun!") print("Really!")                 # SyntaxError: two statements, no separator
```

### The print() function

`print()` shows values on screen. Text must be inside quotes, single or double (or three of either for multi-line text).

```python
print("This will work!")
print('This will also work!')
print('Bangladesh', 2.0, "36 July")   # Output: Bangladesh 2.0 36 July
# print(This will cause an error)     # SyntaxError: no quotes, so Python reads This as a name
```

With several values, `print()` separates them with a space and ends with a new line. Two keyword arguments change that:

| Argument | Controls | Default | Example |
| --- | --- | --- | --- |
| `sep` | text placed between values | one space | `print("a", "b", sep="-")` gives `a-b` |
| `end` | text placed after the last value | new line | `print("Hi", end=" ")` stays on the same line |

```python
print("Learn Basics", end=" --> ")
print("Learn DSA")
# Output: Learn Basics --> Learn DSA
```

### Numbers and math inside print()

Numbers need no quotes, and Python can calculate inside `print()`.

```python
print(358)       # Output: 358
print(3 + 3)     # Output: 6
print(2 ** 5)    # Output: 32   (2 to the power 5)
print(10 // 3)   # Output: 3    (floor division)
```

### Mixing text and numbers

There are three ways. The first and third are the ones to use.

```python
print("I am", 35, "years old.")             # 1. commas: accepts any type, adds spaces
print("I am" + " 35 " + "years old.")        # 2. plus: strings only
# print("I am" + 35 + "years old.")          # TypeError: can only concatenate str (not "int") to str
age = 35
print(f"I am {age} years old.")             # 3. f-string (Chapter 7): clearest and most flexible
```

### Comments

A comment is a note for humans. Python ignores everything from `#` to the end of the line.

```python
# This whole line is a comment
print("Hello")   # a comment after code
```

Python has no special multi-line comment. Put a `#` at the start of each line, or use a triple-quoted string. A triple-quoted string placed first in a function or file is a **docstring** (Chapter 17).

### Indentation

Indentation is part of Python's syntax. Lines that belong together are indented by the same amount, and the standard is **4 spaces**.

```python
if 5 > 2:
    print("Five is greater than two!")   # indented, so it belongs to the if
```

Skipping the indentation raises `IndentationError: expected an indented block`.

If a line gets too long, wrap it inside parentheses and Python continues on the next line:

```python
total = (10 + 20 +
         30 + 40)
```

**Remember:** one statement per line, 4 spaces per indent level, and `#` for comments.

**Watch out:** mixing tabs and spaces in one file causes `TabError`. Configure your editor to insert 4 spaces when you press Tab.

## 3. Variables

A variable is a name that points to a value stored in memory. Think of it as a label on a box: you use the label to find what is inside.

A variable is created the moment you first assign a value with `=`. There is no declaration step, and the same name can later point to a different type.

```python
x = 5          # x is an int
y = "John"     # y is a str
print(x)       # Output: 5
print(y)       # Output: John
x = "Sally"    # x now points to a str
print(x)       # Output: Sally
```

### Naming rules

| Rule | Good | Bad |
| --- | --- | --- |
| Letters, digits and underscores only | `total_price`, `x2` | `my-var`, `my var` |
| Must start with a letter or underscore | `_count`, `age` | `2myvar` |
| Case-sensitive: `age`, `Age`, `AGE` are three variables | `age = 5` | assuming `Age` is the same |
| Cannot be a Python keyword | `class_name` | `class`, `for`, `if` |

Python 3.13 has **35 reserved keywords**: `False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield`. Run `import keyword; print(keyword.kwlist)` to see the list for your version.

### Naming styles

Use names that explain themselves. Three styles exist for multi-word names:

| Style | Example | Used in Python for |
| --- | --- | --- |
| snake\_case | `my_variable_name` | variables, functions, modules (the standard) |
| PascalCase | `MyVariableName` | class names |
| camelCase | `myVariableName` | rarely; common in other languages |

By convention, a value that should never change is written in capitals, such as `MAX_SPEED = 120`. Python does not enforce this.

### Assigning several variables at once

```python
x, y, z = "Orange", "Banana", "Cherry"   # many values, many variables
print(x)   # Orange
print(y)   # Banana
print(z)   # Cherry

x = y = z = "Orange"                     # one value, many variables
print(x, y, z)   # Orange Orange Orange
```

The number of names on the left must match the number of values on the right.

### Unpacking a collection

When values sit in a list or tuple, you can pull them into variables in one line. This is called **unpacking**.

```python
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)   # apple
print(y)   # banana
print(z)   # cherry
```

Unpacking also gives Python its neat swap trick:

```python
a, b = 1, 2
a, b = b, a
print(a, b)   # Output: 2 1
```

### Printing several variables

```python
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)            # Python is awesome   (comma adds spaces)
print(x + y + z)          # Pythonisawesome     (+ joins with no spaces)
print(x + " " + y + " " + z)   # Python is awesome
```

With numbers, `+` adds instead of joining. Using `+` between a string and a number is a `TypeError`.

### Global variables and scope

A variable created outside any function is **global**: functions can read it. A variable created inside a function is **local** and disappears when the function ends.

```python
city = "Dhaka"          # global

def show():
    print(city)         # can read the global

show()                  # Output: Dhaka

def change():
    global city         # needed to CHANGE the global from inside a function
    city = "Sylhet"

change()
print(city)             # Output: Sylhet
```

Without the `global` line, `city = "Sylhet"` would create a new local variable and leave the global untouched. Prefer passing values into functions and returning results (Chapter 17).

**Remember:** a variable is just a name for a value, and assigning a new value to the name does not need any declaration.

**Watch out:** never name a variable after a built-in such as `list`, `str`, `sum` or `max`. It silently replaces the built-in in your notebook (see Chapter 22).

## 4. Data Types and Type Conversion

Every value in Python has a **type** that decides what you can do with it. You can add two numbers, but you cannot divide two words. Python's built-in types fall into these groups:

| Category | Types | Example |
| --- | --- | --- |
| Text | `str` | `"hello"` |
| Numeric | `int`, `float`, `complex` | `42`, `3.14`, `2+3j` |
| Sequence | `list`, `tuple`, `range` | `[1, 2]`, `(1, 2)`, `range(5)` |
| Mapping | `dict` | `{"a": 1}` |
| Set | `set`, `frozenset` | `{1, 2, 3}` |
| Boolean | `bool` | `True`, `False` |
| Binary | `bytes`, `bytearray`, `memoryview` | `b"hi"` |
| None | `NoneType` | `None` (means "no value") |

### Checking a type

```python
x = 5
y = "John"
print(type(x))              # Output: <class 'int'>
print(type(y))              # Output: <class 'str'>
print(isinstance(x, int))   # Output: True  (the better check inside programs)
```

### The three number types

- **int:** whole numbers of any size, positive or negative. Underscores make big numbers readable: `1_000_000`.
- **float:** numbers with a decimal point. Scientific notation uses `e` for the power of 10.
- **complex:** numbers with an imaginary part written with `j`, such as `3 + 5j`.

```python
x = 35e3       # 35 x 10^3 = 35000.0
y = 12E4       # 120000.0
z = -87.7e100  # a very large negative float
print(type(x), type(y), type(z))   # all <class 'float'>

c = 3 + 5j
print(type(c))            # Output: <class 'complex'>
print(c.real, c.imag)     # Output: 3.0 5.0
```

Floats are stored in binary, so some decimals are slightly off. This is normal in every language:

```python
print(0.1 + 0.2)             # Output: 0.30000000000000004
print(round(0.1 + 0.2, 2))   # Output: 0.3
```

For exact money math, use the standard library's `decimal` module.

### Type conversion (casting)

You convert one type to another by calling the type's name as a function.

```python
x = str(3)      # '3'     text
y = int(3)      # 3       whole number
z = float(3)    # 3.0     decimal

print(int(3.9))        # Output: 3     (cuts off the decimal, does not round)
print(round(3.9))      # Output: 4
print(int("42") + 8)   # Output: 50
print(float("2.5"))    # Output: 2.5
print(str(3.1416))     # Output: 3.1416
print(complex(3.1416)) # Output: (3.1416+0j)
```

Some conversions fail:

```python
# int("3.7")     # ValueError: text with a decimal point cannot go straight to int
int(float("3.7"))   # works: 3
# int("hello")   # ValueError
# int(3 + 5j)    # TypeError: complex numbers cannot be converted to other number types
```

**Implicit conversion.** When you mix an `int` and a `float`, Python quietly converts the int, so the result is a float: `5 + 2.0` gives `7.0`.

### Mutable and immutable types

A **mutable** value can be changed in place after it is created. An **immutable** value cannot. This difference explains many behaviors in later chapters.

| Immutable (cannot change in place) | Mutable (can change in place) |
| --- | --- |
| `int`, `float`, `complex`, `bool` | `list` |
| `str` | `dict` |
| `tuple`, `frozenset`, `bytes` | `set`, `bytearray` |

### None

`None` is Python's way to say "nothing here yet". It is the only value of type `NoneType`. Check for it with `is None` (Chapter 5).

**Remember:** `type()` tells you what you have, and `int()`, `float()`, `str()` convert between types.

**Watch out:** `int()` cuts off decimals toward zero. `int(-3.9)` is `-3`, not `-4`.

## 5. Operators

Operators are symbols that perform an action on values. In `x + y`, the `+` is the operator and `x` and `y` are the **operands**.

### Arithmetic operators

| Operator | Name | Example | Result |
| --- | --- | --- | --- |
| `+` | Addition | `7 + 2` | `9` |
| `-` | Subtraction | `7 - 2` | `5` |
| `*` | Multiplication | `7 * 2` | `14` |
| `/` | Division (always a float) | `7 / 2` | `3.5` |
| `%` | Modulus (remainder) | `7 % 2` | `1` |
| `**` | Exponentiation (power) | `7 ** 2` | `49` |
| `//` | Floor division (rounds down) | `7 // 2` | `3` |

```python
print(10 / 2)    # Output: 5.0   (/ always gives a float)
print(-7 // 2)   # Output: -4    (floor division rounds DOWN, toward minus infinity)
print(10 % 3)    # Output: 1
print(4 % 7 + 6) # Output: 10    (the % is done first, then the +)
```

Common uses of `%`: `n % 2 == 0` tests for an even number, and `n % 10` gives the last digit.

### Assignment operators

They store a value in a variable. Most are shortcuts that update a variable using its own value.

| Operator | Example | Same as |
| --- | --- | --- |
| `=` | `x = 5` | `x = 5` |
| `+=` | `x += 3` | `x = x + 3` |
| `-=` | `x -= 3` | `x = x - 3` |
| `*=` | `x *= 3` | `x = x * 3` |
| `/=` | `x /= 3` | `x = x / 3` |
| `%=` | `x %= 3` | `x = x % 3` |
| `//=` | `x //= 3` | `x = x // 3` |
| `**=` | `x **= 3` | `x = x ** 3` |
| `&=`, `\|=`, `^=` | `x &= 3` | `x = x & 3` (bitwise) |
| `>>=`, `<<=` | `x >>= 3` | `x = x >> 3` (bit shifts) |
| `:=` | `(x := 3)` | assigns and returns the value |

```python
score = 10
score += 5      # 15
score *= 2      # 30
print(score)    # Output: 30
```

**The walrus operator `:=`** (Python 3.8+) assigns a value inside a larger expression, so you do not need a separate line:

```python
numbers = [1, 2, 3, 4, 5]
if (count := len(numbers)) > 3:
    print(f"List has {count} elements")   # Output: List has 5 elements
```

### Comparison operators

They compare two values and return `True` or `False`.

| Operator | Meaning | Example (`x = 5`) | Result |
| --- | --- | --- | --- |
| `==` | equal | `x == 5` | `True` |
| `!=` | not equal | `x != 5` | `False` |
| `>` | greater than | `x > 3` | `True` |
| `<` | less than | `x < 3` | `False` |
| `>=` | greater than or equal | `x >= 5` | `True` |
| `<=` | less than or equal | `x <= 4` | `False` |

Python lets you chain comparisons the way you write them in math: `1 < x < 10` means `x` is between 1 and 10.

### Logical operators

| Operator | Meaning | Example |
| --- | --- | --- |
| `and` | `True` only if both sides are true | `x < 5 and x < 10` |
| `or` | `True` if at least one side is true | `x < 5 or x < 4` |
| `not` | reverses the result | `not(x < 5 and x < 10)` |

| a | b | a and b | a or b | not a |
| --- | --- | --- | --- | --- |
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |

Both operators **short-circuit**: `and` stops at the first false value and `or` stops at the first true value. They return one of the operands, not always a bool. This gives a handy default-value trick:

```python
name = "" or "Guest"
print(name)   # Output: Guest   (empty string is falsy, so `or` picks the second value)
```

### Identity operators and the difference between `is` and `==`

| Operator | Returns `True` if |
| --- | --- |
| `is` | both names point to the **same object** in memory |
| `is not` | they point to different objects |

The two operators ask different questions. `==` asks "do these have equal values?" and `is` asks "are these the very same object?"

```python
a = [1, 2, 3]
b = [1, 2, 3]   # a separate list with the same contents
c = a           # another name for the same list

print(a == b)   # Output: True   same values
print(a is b)   # Output: False  different objects
print(a is c)   # Output: True   same object
```

Use `is` mainly for `None`: `if result is None:`. Do not use `is` to compare numbers or strings.

### Membership operators

`in` and `not in` test whether a value is inside a string, list, tuple, set or the keys of a dict.

```python
print("free" in "The best things in life are free!")   # Output: True
print(3 in [1, 2, 3])                                  # Output: True
print("a" in {"a": 1})                                 # Output: True (checks keys)
print(50 not in (10, 20, 30))                          # Output: True
```

### Bitwise operators (short overview)

They work on the binary digits of integers. You will rarely need them as a beginner.

| Operator | Name | Example | Result |
| --- | --- | --- | --- |
| `&` | AND | `5 & 3` | `1` |
| `\|` | OR | `5 \| 3` | `7` |
| `^` | XOR | `5 ^ 3` | `6` |
| `~` | NOT | `~5` | `-6` |
| `<<` | shift left | `5 << 1` | `10` |
| `>>` | shift right | `5 >> 1` | `2` |

### Ternary operator (one-line if/else)

The pattern is `value_if_true if condition else value_if_false`.

```python
num = 6
x = "WEEKEND!" if num > 5 else "Workday"
print(x)   # Output: WEEKEND!

# Chaining works but gets hard to read quickly:
x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"
print(x)   # Output: Sat
```

For three or more outcomes, a normal `if / elif / else` block (Chapter 9) is clearer.

### Operator precedence

When an expression has several operators, Python works in this order, from first to last. Use parentheses whenever you are unsure.

| Order | Operators |
| --- | --- |
| 1 | `( )` parentheses |
| 2 | `**` |
| 3 | `+x`, `-x`, `~x` (unary) |
| 4 | `*`, `/`, `//`, `%` |
| 5 | `+`, `-` |
| 6 | `<<`, `>>` |
| 7 | `&`, then `^`, then `\|` |
| 8 | comparisons, `in`, `is` |
| 9 | `not`, then `and`, then `or` |
| 10 | ternary `if / else` |

```python
print(2 + 3 * 4)     # Output: 14   (multiplication first)
print((2 + 3) * 4)   # Output: 20
print(-2 ** 2)       # Output: -4   (** binds tighter than the minus)
print(2 ** 3 ** 2)   # Output: 512  (** groups right to left: 2 ** 9)
```

**Remember:** `=` stores a value, `==` compares values, and `is` compares identity.

**Watch out:** writing `if x = 5:` is a `SyntaxError`. You almost always want `==`.

## 6. Booleans and Truthiness

A boolean (`bool`) has exactly two values: `True` and `False`. Both start with a capital letter. Every comparison produces one:

```python
print(10 > 9)    # Output: True
print(10 == 9)   # Output: False
print(type(True))   # Output: <class 'bool'>
```

### The bool() function and truthiness

Python can treat **any** value as true or false when a condition needs one. `bool(value)` shows how. Your basics03 notebook lists the values that count as false. Everything else is true.

| Falsy values (count as `False`) | Example |
| --- | --- |
| `False` itself | `bool(False)` gives `False` |
| `None` | `bool(None)` gives `False` |
| zero of any number type | `0`, `0.0`, `0j` |
| empty text | `""` |
| empty collections | `[]`, `()`, `{}`, `set()`, `range(0)` |

```python
print(bool(False), bool(None), bool(0), bool(""))   # Output: False False False False
print(bool(()), bool([]), bool({}))                 # Output: False False False

print(bool("Hello"), bool(15), bool([0]), bool(" "))   # Output: True True True True
```

A non-empty collection is always true, even if it holds only a zero (`[0]`) or a falsy item. A string containing a space, or the word `"False"`, is also true because it is not empty.

### Why truthiness is useful

It lets you write short, readable conditions:

```python
items = []
if not items:                 # clearer than: if len(items) == 0
    print("The list is empty")

name = ""
if name:
    print("Hello,", name)
else:
    print("Please enter a name")   # runs, because "" is falsy
```

### Booleans are numbers underneath

`True` behaves as `1` and `False` as `0`. That is handy for counting:

```python
print(True + True)               # Output: 2
answers = [True, False, True, True]
print(sum(answers))              # Output: 3  (how many are True)
```

### and / or return a value, not always a bool

The logical operators from Chapter 5 return one of their operands:

```python
print(5 and 0)      # Output: 0     (stops at the first falsy value)
print(5 or 0)       # Output: 5     (stops at the first truthy value)
print("" or "x")    # Output: x
print(None or [])   # Output: []
```

### Useful boolean functions

| Function | Returns `True` when | Example |
| --- | --- | --- |
| `all(items)` | every item is truthy (also for an empty list) | `all([1, 2, 3])` gives `True` |
| `any(items)` | at least one item is truthy | `any([0, "", 5])` gives `True` |
| `isinstance(x, int)` | `x` is of that type | `isinstance(5, int)` gives `True` |

**Remember:** zero, empty and `None` are false. Everything else is true.

**Watch out:** `bool("False")` is `True`, because the string is not empty. To read a true/false answer from text, compare it: `answer.lower() == "yes"`.

## 7. Strings

A string (`str`) is a sequence of characters: letters, digits, spaces or symbols. Python has no separate character type, so a single character is just a string of length 1.

### Creating strings

Use single quotes, double quotes, or three of either for text over several lines. Use the other kind of quote to put a quote inside a string.

```python
print("It's alright")                 # Output: It's alright
print("He is called 'Johnny'")        # Output: He is called 'Johnny'
print('He is called "Johnny"')        # Output: He is called "Johnny"

letter = """Dear Sam,
Thanks for the help."""                # triple quotes keep the line breaks
print(letter)
```

### Indexing: picking one character

Each character has a position number (an **index**). Counting starts at **0** from the left, and at **-1** from the right.

```text
  H   e   l   l   o   ,       W   o   r   l   d   !
  0   1   2   3   4   5   6   7   8   9  10  11  12
 -13 -12 -11 -10  -9  -8  -7  -6  -5  -4  -3  -2  -1
```

```python
a = "Hello, World!"
print(a[1])     # Output: e
print(a[-1])    # Output: !
print(len(a))   # Output: 13   (len() counts every character, including spaces)
```

An index that does not exist raises `IndexError: string index out of range`.

### Slicing: picking a range

The pattern is `text[start:stop:step]`. The `start` is included and the `stop` is **not**. Any part can be left out.

```python
b = "Hello, World!"
print(b[2:5])     # Output: llo          (index 2, 3, 4)
print(b[:5])      # Output: Hello        (from the start)
print(b[2:])      # Output: llo, World!  (to the end)
print(b[-5:-2])   # Output: orl          (negative positions)
print(b[::2])     # Output: Hlo ol!      (every 2nd character)
print(b[::-1])    # Output: !dlroW ,olleH   (reversed)
```

A slice never raises an error for going past the end. It just stops there.

### Looping and checking inside a string

```python
for ch in "banana":
    print(ch, end=" ")          # Output: b a n a n a

txt = "The best things in life are free!"
print("free" in txt)            # Output: True
print("expensive" not in txt)   # Output: True
```

### Strings are immutable

You cannot change a character in place. Build a new string instead:

```python
s = "Hello"
# s[0] = "J"        # TypeError: 'str' object does not support item assignment
s = "J" + s[1:]     # new string
print(s)            # Output: Jello
```

### Joining strings

```python
a = "Hello"
b = "World"
print(a + " " + b)   # Output: Hello World   (+ joins)
print("ab" * 3)      # Output: ababab        (* repeats)
print("-" * 20)      # a line of 20 dashes
```

You cannot join a string and a number with `+`. Convert the number first with `str()`, or use an f-string.

### f-strings: the best way to mix text and values

Put an `f` before the opening quote and write values or expressions inside `{ }`. Introduced in Python 3.6, f-strings are now the preferred way to format text.

```python
age = 36
print(f"My name is John, I am {age}")     # Output: My name is John, I am 36
print(f"The price is {20 * 59} dollars")   # Output: The price is 1180 dollars
print(f"{'hello'.upper()}")                # Output: HELLO  (functions work too)
```

After a colon, a **format specifier** controls how the value looks:

| Specifier | Meaning | Example | Result |
| --- | --- | --- | --- |
| `:.2f` | 2 decimal places | `f"{59:.2f}"` | `59.00` |
| `:,` | thousands separator | `f"{1234567:,}"` | `1,234,567` |
| `:.1%` | percentage | `f"{0.256:.1%}"` | `25.6%` |
| `:>6` | right-align in 6 spaces | `f"{'hi':>6}"` | `"    hi"` |
| `:<6` | left-align | `f"{'hi':<6}"` | `"hi    "` |
| `:^6` | center | `f"{'hi':^6}"` | `"  hi  "` |
| `:05d` | pad with zeros to 5 digits | `f"{42:05d}"` | `00042` |
| `:b`, `:x` | binary, hexadecimal | `f"{255:b} {255:x}"` | `11111111 ff` |
| `=` | show name and value (debugging) | `x = 5` then `f"{x=}"` | `x=5` |

Older styles still appear in other people's code: `"{} is {}".format("Sky", "blue")` and `"%s is %d" % ("Ann", 30)`. Use f-strings in your own code.

### Escape characters

A backslash `\` followed by a character inserts something that is hard to type.

| Code | Result | Code | Result |
| --- | --- | --- | --- |
| `\'` | single quote | `\n` | new line |
| `\"` | double quote | `\t` | tab |
| `\\` | one backslash | `\r` | carriage return |
| `\b` | backspace | `\f` | form feed |
| `\ooo` | octal value, e.g. `\101` is `A` | `\xhh` | hex value, e.g. `\x41` is `A` |

```python
print("We are the so-called \"Vikings\" from the north.")   # escaped quotes
print("Line 1\nLine 2")      # two lines
print("Name\tAge")            # tab gap
print("C:\\Users\\Sam")       # Output: C:\Users\Sam
print(r"C:\new\folder")      # raw string: backslashes are kept as typed
```

### String methods

A method is a function that belongs to a value, called with a dot: `text.upper()`. **Every string method returns a new string and leaves the original unchanged.** Your basics02 notebook lists 47; they are grouped by job below, with Python 3.13 behavior.

**Change the case**

| Method | What it does | Example | Result |
| --- | --- | --- | --- |
| `upper()` | all capitals | `"hi".upper()` | `'HI'` |
| `lower()` | all lowercase | `"HI".lower()` | `'hi'` |
| `capitalize()` | first letter capital, rest lowercase | `"hello world".capitalize()` | `'Hello world'` |
| `title()` | first letter of each word capital | `"hello world".title()` | `'Hello World'` |
| `swapcase()` | swaps upper and lower | `"Hello".swapcase()` | `'hELLO'` |
| `casefold()` | strong lowercase for comparing text in any language | `"Straße".casefold()` | `'strasse'` |

**Remove or add spaces and padding**

| Method | What it does | Example | Result |
| --- | --- | --- | --- |
| `strip()` | removes spaces (or given characters) from both ends | `"  hi  ".strip()` | `'hi'` |
| `lstrip()` | removes from the left end | `"  hi  ".lstrip()` | `'hi  '` |
| `rstrip()` | removes from the right end | `"  hi  ".rstrip()` | `'  hi'` |
| `center(w, c)` | centers in width `w` | `"hi".center(6, "*")` | `'**hi**'` |
| `ljust(w, c)` | left-justifies | `"hi".ljust(5, ".")` | `'hi...'` |
| `rjust(w, c)` | right-justifies | `"hi".rjust(5, ".")` | `'...hi'` |
| `zfill(w)` | pads with zeros on the left | `"42".zfill(5)` | `'00042'` |
| `expandtabs(n)` | turns tabs into spaces | `"a\tb".expandtabs(4)` | `'a   b'` |

**Search and count**

| Method | What it does | Example | Result |
| --- | --- | --- | --- |
| `find(x)` | first position of `x`, or `-1` if missing | `"banana".find("n")` | `2` |
| `rfind(x)` | last position, or `-1` | `"banana".rfind("n")` | `4` |
| `index(x)` | like `find`, but raises `ValueError` if missing | `"banana".index("n")` | `2` |
| `rindex(x)` | like `rfind`, but raises `ValueError` | `"banana".rindex("n")` | `4` |
| `count(x)` | how many times `x` appears | `"banana".count("a")` | `3` |
| `startswith(x)` | begins with `x` (a tuple of options works) | `"report.pdf".startswith("r")` | `True` |
| `endswith(x)` | ends with `x` | `"report.pdf".endswith(".pdf")` | `True` |

**Replace, split and join**

| Method | What it does | Example | Result |
| --- | --- | --- | --- |
| `replace(old, new)` | swaps every `old` for `new` | `"Hello".replace("H", "J")` | `'Jello'` |
| `split(sep)` | breaks into a list (whitespace if no `sep`) | `"Hello, World!".split(",")` | `['Hello', ' World!']` |
| `rsplit(sep, n)` | like `split`, counting splits from the right | `"a,b,c".rsplit(",", 1)` | `['a,b', 'c']` |
| `splitlines()` | splits at line breaks | `"a\nb".splitlines()` | `['a', 'b']` |
| `partition(sep)` | splits at the first `sep` into 3 parts | `"key=value".partition("=")` | `('key', '=', 'value')` |
| `rpartition(sep)` | splits at the last `sep` | `"a=b=c".rpartition("=")` | `('a=b', '=', 'c')` |
| `join(items)` | glues items together using the string between them | `",".join(["a", "b"])` | `'a,b'` |
| `removeprefix(x)` | drops `x` from the start (3.9+) | `"prefix_x".removeprefix("prefix_")` | `'x'` |
| `removesuffix(x)` | drops `x` from the end (3.9+) | `"x.txt".removesuffix(".txt")` | `'x'` |

**Test what a string contains** (each returns `True` or `False`, and `False` for an empty string)

| Method | True when every character is... | Example | Result |
| --- | --- | --- | --- |
| `isalpha()` | a letter | `"abc".isalpha()` | `True` |
| `isdigit()` | a digit | `"123".isdigit()` | `True` |
| `isdecimal()` | a decimal digit (strictest) | `"123".isdecimal()` | `True` |
| `isnumeric()` | a numeric character, including fractions | `"½".isnumeric()` | `True` |
| `isalnum()` | a letter or digit | `"abc1".isalnum()` | `True` |
| `isspace()` | whitespace | `"  ".isspace()` | `True` |
| `isupper()` / `islower()` | upper / lower case (ignoring non-letters) | `"ABC".isupper()` | `True` |
| `istitle()` | the string follows title-case rules | `"Hello World".istitle()` | `True` |
| `isidentifier()` | the text is a valid variable name | `"my_var".isidentifier()` | `True` |
| `isascii()` | ASCII only | `"abc".isascii()` | `True` |
| `isprintable()` | printable (no line breaks etc.) | `"a\nb".isprintable()` | `False` |

A decimal point is not a digit, so `"12.5".isdigit()` is `False`. To check numbers like that, try `float(text)` inside a `try` block (Chapter 19).

**Formatting and encoding (less common)**

| Method | What it does | Example | Result |
| --- | --- | --- | --- |
| `format()` | fills `{}` placeholders | `"{} is {}".format("Sky", "blue")` | `'Sky is blue'` |
| `format_map(d)` | fills `{name}` placeholders from a dict | `"{a}-{b}".format_map({"a": 1, "b": 2})` | `'1-2'` |
| `maketrans()` and `translate()` | swap characters using a table | `"aabbcc".translate(str.maketrans("abc", "123"))` | `'112233'` |
| `encode()` | turns text into bytes | `"é".encode("utf-8")` | `b'\xc3\xa9'` |

### Comparing strings

Strings compare character by character using each character's code number. Capital letters come before lowercase ones, so `"Z" < "a"` is `True` and `"apple" < "Apple"` is `False`. Compare with `.lower()` on both sides when case should not matter. `ord("A")` gives `65` and `chr(97)` gives `'a'`.

### Chaining methods

Methods can be chained because each returns a string:

```python
raw = "  the quick fox  "
print(" ".join(w.capitalize() for w in raw.strip().split()))   # Output: The Quick Fox
```

**Remember:** strings are immutable. Every method hands back a new string, so assign it if you want to keep it: `text = text.strip()`.

**Watch out:** `text.upper()` on its own line changes nothing, because the result is thrown away.

## 8. Getting User Input and Building Small Programs

So far every value has been typed into the code. The `input()` function pauses the program, shows a message (the **prompt**), waits for the user to type and press Enter, and hands back what they typed.

```python
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")
# Run:    What is your name? Sam
# Output: Nice to meet you, Sam!
```

Put a space at the end of the prompt text so the user's typing does not touch it.

### input() always returns a string

Even if the user types `30`, you get the text `"30"`. Convert it with `int()` or `float()` before doing math (Chapter 4).

```python
age = input("Age: ")          # user types 30
print(type(age))               # Output: <class 'str'>
next_year = int(age) + 1       # convert first, then add
print(f"Next year you will be {next_year}.")   # Output: Next year you will be 31.
```

If the user types something that cannot be converted, such as `abc`, Python stops with `ValueError: invalid literal for int() with base 10: 'abc'`. Chapter 19 shows how to handle that gracefully.

### Reading several values in one line

`split()` breaks the text into pieces, and unpacking (Chapter 3) puts each piece in a variable.

```python
a, b = input("Enter two numbers separated by a space: ").split()
print(f"{a} + {b} = {int(a) + int(b)}")
# Run:    Enter two numbers separated by a space: 4 5
# Output: 4 + 5 = 9
```

### Three small programs

Each one follows the same pattern: **input, convert, calculate, output**.

**1. Body mass index**

```python
weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))
bmi = weight / height ** 2
print(f"Your BMI is {bmi:.1f}")
# Run with 70 and 1.75 -> Output: Your BMI is 22.9
```

**2. Temperature converter**

```python
celsius = float(input("Temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}°C = {fahrenheit:.1f}°F")
# Run with 36.6 -> Output: 36.6°C = 97.9°F
```

**3. Shopping total**

```python
price = float(input("Price per item: "))
qty = int(input("Quantity: "))
print(f"Total: {price * qty:.2f}")
# Run with 2.5 and 4 -> Output: Total: 10.00
```

**Remember:** `input()` gives text. Convert before you calculate.

**Watch out:** `input("5") + input("5")` joins two strings and gives `"55"`, not `10`. This is the most common beginner surprise.

## 9. Conditional Statements

Conditionals let a program choose what to do. Python checks a condition (anything that is `True` or `False`, Chapter 6) and runs an indented block only if the condition holds.

### if, elif and else

```python
score = 85

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")      # runs: this is the first true condition
elif score >= 70:
    print("Grade C")
else:
    print("Not passed")
# Output: Grade B
```

How it works:

1. Python tests the `if` condition first.
2. If it is false, it tests each `elif` in order.
3. The **first** true branch runs, and all the others are skipped.
4. `else` (optional) runs only when nothing above was true.

The colon `:` after each condition and the 4-space indent are required.

| Part | How many allowed | Needs a condition |
| --- | --- | --- |
| `if` | exactly 1, always first | yes |
| `elif` | any number | yes |
| `else` | 0 or 1, always last | no |

### Order matters

Because only the first true branch runs, test the most specific condition first. If the code above tested `score >= 70` first, a score of 95 would get "Grade C".

### Combining conditions

Use the logical operators from Chapter 5.

```python
age = 20
has_id = True

if age >= 18 and has_id:
    print("Welcome")                # Output: Welcome

if 13 <= age <= 19:                 # chained comparison
    print("Teenager")

if age < 5 or age > 65:
    print("Discount")
```

### Nested conditions

An `if` can sit inside another `if`. Each level adds 4 more spaces.

```python
x = 15
if x > 10:
    print("above 10")
    if x > 20:
        print("above 20")
    else:
        print("20 or below")
# Output: above 10
#         20 or below
```

Two levels are fine. If you need more, combine conditions with `and` or move the code into a function (Chapter 17).

### Checking truthiness and membership

Conditions can use anything from earlier chapters:

```python
cart = []
if not cart:                       # an empty list is falsy
    print("Cart is empty")

if "@" in "sam@example.com":       # membership test
    print("Looks like an email")

value = None
if value is None:                  # identity test for None
    print("No value yet")
```

### One-line forms

A single short statement can follow the colon on the same line, but a normal indented block is easier to read. The ternary expression from Chapter 5 is the clean one-line option:

```python
status = "adult" if age >= 18 else "minor"
```

### The pass statement

A block cannot be empty. Write `pass` as a placeholder when you want to fill it in later.

```python
if score > 50:
    pass     # TODO: add code here
```

### match: choosing between many fixed cases (Python 3.10+)

`match` compares one value against a list of patterns. It reads more clearly than a long `elif` chain when you are checking one value against many options.

```python
def http_message(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500 | 502 | 503:        # | means "or"
            return "Server error"
        case _:                      # _ matches anything else (the default)
            return "Unknown"

print(http_message(404))   # Output: Not Found
print(http_message(503))   # Output: Server error
print(http_message(999))   # Output: Unknown
```

Only the first matching `case` runs, and there is no fall-through to the next one. Patterns can also take apart lists and tuples, and add an `if` guard:

```python
def command(text):
    match text.split():
        case ["go", direction]:       # a 2-item list starting with "go"
            return f"going {direction}"
        case ["quit"]:
            return "bye"
        case _:
            return "unknown command"

print(command("go north"))   # Output: going north

def where(point):
    match point:
        case (0, 0):
            return "origin"
        case (x, 0):
            return f"on the x-axis at {x}"
        case (x, y) if x == y:   # guard: extra condition
            return "on the diagonal"
        case _:
            return "somewhere else"

print(where((5, 0)))   # Output: on the x-axis at 5
```

The Python tutorial covers more pattern types in [More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html).

**Remember:** `if` checks first, `elif` checks next, `else` catches the rest, and exactly one branch runs.

**Watch out:** use `==` to compare and `=` to assign. Also keep each `elif` on the same indent level as its `if`.

## 10. Loops

A loop repeats a block of code. Python has two kinds: `for` repeats once per item in a collection, and `while` repeats as long as a condition stays true.

| Use | When |
| --- | --- |
| `for` | you know what to loop over: a list, a string, a range of numbers |
| `while` | you do not know in advance how many times, such as "until the user types quit" |

### The for loop

```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
# Output: apple
#         banana
#         cherry
```

The variable `fruit` takes the next item on each pass. You can name it anything. You can loop over any **iterable**: a list, tuple, set, dict, string or `range`.

```python
for ch in "hi":
    print(ch)          # Output: h  then  i
```

### range(): looping over numbers

`range(start, stop, step)` produces numbers from `start` up to, but **not including**, `stop`. Like slicing, `start` defaults to 0 and `step` to 1.

```python
for i in range(5):
    print(i, end=" ")        # Output: 0 1 2 3 4

print(list(range(2, 10, 3)))   # Output: [2, 5, 8]
print(list(range(5, 0, -1)))   # Output: [5, 4, 3, 2, 1]   (counting down)
```

`range` does not build the whole list in memory, so `range(1_000_000)` is cheap. Wrap it in `list()` only when you want to see the numbers.

To add up 1 to 100:

```python
total = 0
for n in range(1, 101):
    total += n
print(total)   # Output: 5050
```

### enumerate() and zip(): the better ways

Two patterns appear in your basics04 notebook, and both beat writing `range(len(...))`.

```python
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):          # index and item together
    print(f"Index {index}: {fruit}")             # Output: Index 0: apple ...

for number, fruit in enumerate(fruits, start=1):   # start counting at 1
    print(number, fruit)                            # Output: 1 apple ...

names = ["Alice", "Bob"]
scores = [85, 92]
for name, score in zip(names, scores):          # two lists in parallel
    print(f"{name} scored {score}")             # Output: Alice scored 85 ...
```

`zip` stops at the shortest list. Use `reversed(items)` to loop backward and `sorted(items)` to loop in order without changing the original.

### The while loop

```python
count = 3
while count > 0:
    print(count, end=" ")
    count -= 1
print("liftoff")
# Output: 3 2 1 liftoff
```

The three parts of a safe `while` loop: a starting value, a condition, and a line **inside the loop that moves toward ending it** (`count -= 1`). Forget the last part and you get an infinite loop. Press the stop button in Jupyter, or Ctrl+C in a terminal, to interrupt.

A `while True:` loop runs until a `break` stops it. It suits "keep asking until the answer is valid":

```python
while True:
    answer = input("Type yes to continue: ")
    if answer.lower() == "yes":
        break
```

### break, continue and else

| Keyword | Effect |
| --- | --- |
| `break` | leaves the loop immediately |
| `continue` | skips the rest of this pass and goes to the next one |
| `else` (after the loop) | runs only if the loop finished **without** hitting `break` |

```python
for n in [1, 2, 3, 4, 5]:
    if n == 4:
        break               # stop completely
    print(n, end=" ")        # Output: 1 2 3

for n in range(6):
    if n % 2 == 0:
        continue            # skip even numbers
    print(n, end=" ")        # Output: 1 3 5
```

The loop `else` is often used for searching. This prints the prime numbers below 10:

```python
for n in range(2, 10):
    for d in range(2, n):
        if n % d == 0:
            break           # n has a divisor, so it is not prime
    else:
        print(n, end=" ")    # no break happened: n is prime
# Output: 2 3 5 7
```

### Nested loops

A loop inside a loop runs the inner one fully for every pass of the outer one. Your basics04 notebook uses this to print a matrix.

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end="\t")
    print()                  # new line after each row
# Output: 1  2  3
#         2  4  6
#         3  6  9
```

```python
for i in range(1, 5):
    print("*" * i)
# Output: *
#         **
#         ***
#         ****
```

### Do not change a list while looping over it

Adding or removing items in the list you are looping over skips items or behaves unpredictably. Loop over a copy (`for x in items[:]:`) or build a new list (Chapter 16).

### A classic exercise: FizzBuzz

Print 1 to 15, but write `Fizz` for multiples of 3, `Buzz` for multiples of 5, and `FizzBuzz` for both.

```python
for i in range(1, 16):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

**Remember:** `for` walks through items, `while` repeats on a condition, and `range(5)` stops at 4.

**Watch out:** the loop variable keeps its last value after the loop ends. After `for k in range(3): pass`, `k` is still `2`.

## 11. Lists

A list stores an ordered collection of items in square brackets. It is the most-used data structure in Python. Three properties define it:

- **Ordered:** items stay in the order you put them in.
- **Mutable:** you can change, add and remove items after the list is created.
- **Indexed:** each item has a position number, starting at 0.

A list can hold any mix of types, and it can hold duplicates.

### Creating a list

| Way | Example | Result |
| --- | --- | --- |
| Square brackets (most common) | `[1, "apple", 3.14, True]` | a mixed list |
| Empty list | `[]` or `list()` | `[]` |
| `list()` from any iterable | `list("hello")` | `['h', 'e', 'l', 'l', 'o']` |
| `list()` from a range | `list(range(5))` | `[0, 1, 2, 3, 4]` |
| `list()` from a tuple | `list((1, 2, 3))` | `[1, 2, 3]` |
| `list()` from a dict (gives keys) | `list({'a': 1, 'b': 2})` | `['a', 'b']` |
| Comprehension (Chapter 16) | `[x**2 for x in range(5)]` | `[0, 1, 4, 9, 16]` |
| Repetition `*` | `[0] * 5` | `[0, 0, 0, 0, 0]` |
| Slicing a copy | `original[:]` | a new list with the same items |
| Unpacking `*` | `[*[1, 2], *[3, 4]]` | `[1, 2, 3, 4]` |

```python
empty_list = []
mixed_list = [1, "apple", 3.14, True]
from_string = list("hello")          # ['h', 'e', 'l', 'l', 'o']
zeros = [0] * 5                       # [0, 0, 0, 0, 0]
pattern = ["a", "b"] * 3              # ['a', 'b', 'a', 'b', 'a', 'b']
combined = [*[1, 2], *[3, 4]]         # [1, 2, 3, 4]
```

The standard library can build lists too. `itertools.combinations([1, 2, 3], 2)` gives all pairs, so `list(itertools.combinations([1, 2, 3], 2))` is `[(1, 2), (1, 3), (2, 3)]`. A `deque` from `collections` converts back with `list(d)`. `copy.copy(items)` makes a copy (see Copying below).

### How a list is stored (references)

A list does not hold the values themselves. It holds **references**: pointers to objects stored elsewhere in memory.

```text
numbers = [10, 20, [30, 40]]

  list:   [ ref ]   [ ref ]   [ ref ]
            |         |         |
            v         v         v
           10        20     [30, 40]   <- a separate list object
```

This explains two facts from your notebook:

- Changing a **mutable** object inside the list (like that inner list) changes the original object.
- "Changing" an **immutable** item (a number or string) really puts a *new* object in that slot. The old object is untouched.

### Accessing items

```python
a = [10, 20, 30, 40]
print(a[0])    # Output: 10   (first)
print(a[2])    # Output: 30
print(a[-1])   # Output: 40   (last)
print(a[-2])   # Output: 30   (second from the end)
```

An index outside the list raises `IndexError: list index out of range`.

**Slicing** works exactly like strings (Chapter 7): `a[start:stop:step]`, with the stop not included.

```python
a = [10, 20, 30, 40, 50, 60]
print(a[1:4])    # Output: [20, 30, 40]
print(a[:3])     # Output: [10, 20, 30]
print(a[3:])     # Output: [40, 50, 60]
print(a[::2])    # Output: [10, 30, 50]
print(a[::-1])   # Output: [60, 50, 40, 30, 20, 10]   (reversed copy)
```

**Nested lists** are lists inside lists, used for tables and grids. Chain the indexes: first the row, then the column.

```python
matrix = [[10, 20, 30],
          [40, 50, 60]]
print(matrix[0])      # Output: [10, 20, 30]   (first row)
print(matrix[1][2])   # Output: 60             (row 1, column 2)

matrix[0][1] = 99     # modify an inner item
print(matrix)         # Output: [[10, 99, 30], [40, 50, 60]]
```

### Adding items

| Method | What it does | Example | List afterwards |
| --- | --- | --- | --- |
| `append(x)` | adds **one** item at the end | `a = [1, 2]`, `a.append(3)` | `[1, 2, 3]` |
| `insert(i, x)` | adds at position `i`, shifting the rest right | `a = [1, 3]`, `a.insert(1, 2)` | `[1, 2, 3]` |
| `extend(iterable)` | adds **each** item of another collection | `a = [1, 2]`, `a.extend([3, 4])` | `[1, 2, 3, 4]` |
| `+` | joins two lists into a **new** list | `[1, 2] + [3]` | `[1, 2, 3]` |

```python
a = [1, 2]
a.append(3)
a.append([4, 5, 6])   # a list passed to append goes in as ONE nested item
print(a)              # Output: [1, 2, 3, [4, 5, 6]]

b = [1, 2]
b.extend([3, 4])      # a list
b.extend((5, 6))      # a tuple
# b.extend(8)         # TypeError: 'int' object is not iterable
print(b)              # Output: [1, 2, 3, 4, 5, 6]
```

`extend` accepts a set too, but a set has no fixed order, so the new items can land in any order. The difference between `append` and `extend` is one of the most common beginner questions: `append` adds one thing, `extend` adds many.

### Updating items

Because lists are mutable, assign to an index or a slice.

```python
a = [10, 20, 30, 40, 50]
a[1] = 25               # one item
print(a)                # Output: [10, 25, 30, 40, 50]

a = [10, 20, 30, 40, 50]
a[1:4] = [200, 300]     # replace items 1, 2, 3 with two new ones
print(a)                # Output: [10, 200, 300, 50]   (the list got shorter)
```

A slice can be replaced by a list of a different length, and the list grows or shrinks to fit.

### Removing items

| Tool | Removes | Returns | If missing |
| --- | --- | --- | --- |
| `remove(x)` | the **first** item equal to `x` | nothing | `ValueError` |
| `pop()` | the last item | that item | `IndexError` if the list is empty |
| `pop(i)` | the item at index `i` | that item | `IndexError` |
| `del a[i]` | the item at index `i` | nothing | `IndexError` |
| `del a[i:j]` | a slice | nothing | none |
| `clear()` | everything | nothing | none |

```python
a = [1, 2, 3, 2]
a.remove(2)
print(a)                 # Output: [1, 3, 2]   (only the first 2 went)

a = [10, 20, 30, 40]
last = a.pop()           # removes 40
second = a.pop(1)        # removes 20
print(a, last, second)   # Output: [10, 30] 40 20

a = [10, 20, 30, 40, 50]
del a[1]
print(a)                 # Output: [10, 30, 40, 50]
del a[1:3]
print(a)                 # Output: [10, 50]

a = [1, 2, 3]
a.clear()
print(a)                 # Output: []
```

### Looping over a list

Your notebook shows six ways. In practice these three cover almost everything:

```python
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:                         # 1. the items
    print(fruit)

for index, fruit in enumerate(fruits):       # 2. index and item (the Pythonic way)
    print(f"Index {index}: {fruit}")

for name, score in zip(["Alice", "Bob"], [85, 92]):   # 3. two lists together
    print(f"{name} scored {score}")
```

The other three still work: `for i in range(len(fruits))` (index only), a `while` loop with a counter, and a list comprehension (Chapter 16). For nested lists, use a loop inside a loop:

```python
matrix = [[1, 2, 3], [4, 5, 6]]
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()
# Output: 1 2 3
#         4 5 6
```

### Other list methods and functions

| Tool | What it does | Example | Result |
| --- | --- | --- | --- |
| `len(a)` | number of items | `len([1, 2, 2, 3])` | `4` |
| `a.count(x)` | how many times `x` appears | `[1, 2, 2, 3].count(2)` | `2` |
| `a.index(x)` | position of the first `x` (`ValueError` if absent) | `[1, 2, 2, 3].index(3)` | `3` |
| `a.sort()` | sorts the list **in place** | `n = [3, 1, 2]`, `n.sort()` | `n` is `[1, 2, 3]` |
| `a.sort(reverse=True)` | sorts high to low | `n.sort(reverse=True)` | `n` is `[3, 2, 1]` |
| `sorted(a)` | returns a **new** sorted list | `sorted([3, 1, 2])` | `[1, 2, 3]` |
| `a.reverse()` | reverses in place | `n = [1, 2, 3]`, `n.reverse()` | `n` is `[3, 2, 1]` |
| `a.copy()` | shallow copy | `b = a.copy()` | a new list |
| `min(a)`, `max(a)`, `sum(a)` | smallest, largest, total | `sum([1, 2, 2, 3])` | `8` |
| `x in a` | membership test | `3 in [1, 2, 3]` | `True` |

To sort by something other than the value itself, pass a `key` function: `sorted(["banana", "kiwi", "apple"], key=len)` gives `['kiwi', 'apple', 'banana']`.

`a.sort()` returns `None`. A line like `a = a.sort()` replaces your list with `None`, a classic mistake.

### Copying a list: assignment does not copy

```python
b = [1, 2, 3]
c = b            # c is the SAME list under another name
d = b.copy()     # d is a NEW list

c.append(4)
print(b)         # Output: [1, 2, 3, 4]   (b changed too!)
print(d)         # Output: [1, 2, 3]
print(b is c, b is d)   # Output: True False
```

There are three levels of copying:

| Copy method | Makes | Inner (nested) lists |
| --- | --- | --- |
| `c = b` | no copy, just a second name | same list |
| `b.copy()`, `b[:]`, `list(b)`, `copy.copy(b)` | a new outer list (**shallow** copy) | **shared** with the original |
| `copy.deepcopy(b)` | a new outer list and new inner lists | independent |

```python
import copy
x = [[1, 2], [3]]
shallow = x.copy()
shallow[0].append(99)
print(x)            # Output: [[1, 2, 99], [3]]   (shared inner list changed)

deep = copy.deepcopy(x)
deep[0].append(5)
print(x)            # Output: [[1, 2, 99], [3]]   (unchanged)
```

### Flattening a nested list

A comprehension with two `for` parts reads in the same order as nested loops:

```python
matrix = [[1, 2], [3, 4], [5, 6]]
flattened = [item for row in matrix for item in row]
print(flattened)    # Output: [1, 2, 3, 4, 5, 6]
```

### Common pitfall: multiplying a list of lists

`[[0] * 3] * 3` does **not** make three separate rows. It makes three references to one row.

```python
grid = [[0] * 3] * 3           # WRONG
grid[0][0] = 1
print(grid)    # Output: [[1, 0, 0], [1, 0, 0], [1, 0, 0]]   all rows changed!

grid = [[0] * 3 for _ in range(3)]   # RIGHT: a new row each time
grid[0][0] = 1
print(grid)    # Output: [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

### Unpacking a list

From Chapter 3, with a `*` to collect the extras:

```python
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)   # Output: 1 [2, 3, 4] 5
```

### Lists as stacks

`append` and `pop` together make a stack (last in, first out): `append` pushes and `pop` takes the most recent item. For a queue (first in, first out) use `collections.deque`, because removing from the front of a list is slow.

### Removing duplicates while keeping order

```python
print(list(dict.fromkeys([1, 2, 2, 3, 1])))   # Output: [1, 2, 3]
```

If order does not matter, `list(set(items))` is shorter (Chapter 13).

**Remember:** lists are mutable, indexes start at 0, and `b = a` shares one list rather than copying it.

**Watch out:** do not remove items from a list while looping over it. Build a new list instead, for example `[x for x in a if x != 2]`.

## 12. Tuples

A tuple is an **ordered, immutable** collection. It looks like a list, but once it is created you cannot add, remove or replace its items. Tuples can hold mixed types and duplicates.

Use a tuple for a fixed group of values that belong together, such as a point `(x, y)`, an RGB color `(255, 0, 0)` or a date `(2026, 12, 9)`. Python can also use tuples as dictionary keys and in sets, which lists cannot do.

### Creating a tuple

| Way | Example | Result |
| --- | --- | --- |
| Parentheses | `(1, 2, 3)` | `(1, 2, 3)` |
| Empty tuple | `()` | `()` |
| **Single item: trailing comma needed** | `(5,)` | a tuple of one item |
| No parentheses (packing) | `tup = 1, 2, 3` | `(1, 2, 3)` |
| `tuple()` from any iterable | `tuple("ab")`, `tuple(range(3))` | `('a', 'b')`, `(0, 1, 2)` |
| Unpacking `*` | `(*[1, 2], *(3, 4), 5)` | `(1, 2, 3, 4, 5)` |
| Generator expression | `tuple(x**2 for x in range(5))` | `(0, 1, 4, 9, 16)` |

```python
mixed_types = (1, "hello", 3.14, True)
single_element = (5,)      # a tuple
not_a_tuple = (5)          # just the integer 5, because () is only grouping here
print(type(single_element), type(not_a_tuple))
# Output: <class 'tuple'> <class 'int'>

tup = 1, 2, 3              # it is the comma that makes a tuple, not the parentheses
single_tup = 4,
print(type(tup), type(single_tup))   # both <class 'tuple'>
```

### Accessing items

Indexing and slicing work exactly like lists.

```python
tup = (10, 20, 30, 40, 50)
print(tup[0])      # Output: 10
print(tup[-1])     # Output: 50
print(tup[1:4])    # Output: (20, 30, 40)    (a slice is a tuple)
print(tup[::-1])   # Output: (50, 40, 30, 20, 10)
```

### Immutability: what you can and cannot do

```python
tup = (1, 2, 3)
# tup[0] = 99        # TypeError: 'tuple' object does not support item assignment
# tup.append(4)      # AttributeError: tuples have no append
```

There is one subtlety. A tuple cannot change **which objects it holds**, but if one of those objects is mutable, that object can still change:

```python
tp = (1, [2, 3])
tp[1].append(4)
print(tp)      # Output: (1, [2, 3, 4])
```

To "change" a tuple, build a new one: `tup = tup + (4,)`.

### Operations

| Operation | Example | Result |
| --- | --- | --- |
| Concatenate `+` (both sides must be tuples) | `(1, 2, 3) + ('a', 'b')` | `(1, 2, 3, 'a', 'b')` |
| Repeat `*` | `(1, 2) * 3` | `(1, 2, 1, 2, 1, 2)` |
| Membership | `20 in (10, 20, 30)` | `True` |
| Not in | `50 not in (10, 20, 30)` | `True` |

### Methods and functions

A tuple has only two methods, because it cannot change.

```python
tup = (10, 20, 30, 20, 40)
print(tup.count(20))   # Output: 2    (how many times)
print(tup.index(30))   # Output: 2    (position of the first match)
print(len(tup))        # Output: 5
print(max(tup))        # Output: 40
print(min(tup))        # Output: 10
print(sum(tup))        # Output: 120
```

### Packing and unpacking

**Packing** puts values into a tuple. **Unpacking** pulls them back out into variables. The number of variables must match, unless you use `*` to collect the extras into a list.

```python
person = ("Alice", 25, "Developer")     # packing
name, age, job = person                 # unpacking
print(name, age, job)                   # Output: Alice 25 Developer

numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers          # extended unpacking
print(first, middle, last)              # Output: 1 [2, 3, 4] 5
```

Functions return several values by returning a tuple:

```python
def min_max(values):
    return min(values), max(values)      # returns a tuple

lowest, highest = min_max([3, 1, 2])
print(lowest, highest)                   # Output: 1 3
```

The swap trick from Chapter 3, `a, b = b, a`, is tuple packing and unpacking in one line.

### Named tuples

A plain tuple makes you remember what position 2 means. `namedtuple` from the `collections` module lets you use names as well as positions.

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y", "z"])
p = Point(10, 20, 30)

print(p.x, p.y, p.z)    # Output: 10 20 30
print(p[0])             # Output: 10   (index still works)
print(p)                # Output: Point(x=10, y=20, z=30)
```

In your basics05 notebook the comment on this cell says `# Output: 10 20`, but the cell prints all three values: `10 20 30`.

### Deleting a tuple

You cannot delete one item, but you can delete the whole variable with `del`:

```python
tup = (1, 2, 3)
del tup
# print(tup)    # NameError: name 'tup' is not defined
```

### Tuple or list?

Choose a **tuple** when the data should not change, when it is a fixed-size record of different kinds of things, or when you need a dictionary key. Choose a **list** for a collection that grows, shrinks or is sorted. A tuple also uses a little less memory than the same list. Chapter 15 compares all four collections side by side.

**Remember:** the comma makes the tuple. `(5,)` is a tuple and `(5)` is the number 5.

**Watch out:** tuple methods and slices never change a tuple. Operations like `tup + (4,)` build a new one, so assign the result if you want to keep it.

## 13. Sets

A set is an **unordered** collection of **unique** items. Think of the mathematical idea of a set: a bag of distinct things where duplicates collapse into one and position does not matter. Sets are mutable, but every item inside must be immutable (numbers, strings and tuples are fine; lists and dicts are not).

Use a set when you need to remove duplicates, test "is this in the group?" quickly, or compare two groups (what they share, what is different).

### Creating a set

```python
fruits = {"apple", "banana", "cherry"}
numbers = {1, 2, 2, 3}
print(numbers)              # Output: {1, 2, 3}   (the duplicate 2 vanished)

letters = set("hello")      # set() converts any iterable
print(letters == {"h", "e", "l", "o"})   # Output: True

unique = set([3, 1, 3])
print(unique)               # Output: {1, 3}
```

An **empty set** must be written `set()`. The notation `{}` creates an empty **dictionary**:

```python
print(type({}))       # Output: <class 'dict'>
print(type(set()))    # Output: <class 'set'>
```

### Sets have no order and no index

There is no `my_set[0]`. The order you see when printing can differ between runs, so never rely on it. If you need sorted output, use `sorted(my_set)`, which returns a list.

```python
print(sorted({3, 1, 2}))    # Output: [1, 2, 3]
```

### Adding and removing items

| Method | What it does | If the item is missing |
| --- | --- | --- |
| `add(x)` | adds one item (nothing happens if it is already there) | n/a |
| `update(iterable)` | adds many items | n/a |
| `remove(x)` | removes `x` | raises `KeyError` |
| `discard(x)` | removes `x` | does nothing |
| `pop()` | removes and returns an **arbitrary** item | `KeyError` if the set is empty |
| `clear()` | removes everything | n/a |

```python
s = {1, 2}
s.add(3)
s.add(2)          # already there, so no change
s.update([4, 5])
s.remove(5)
s.discard(99)      # safe, even though 99 is not in the set
print(s)           # Output: {1, 2, 3, 4}
```

### Membership: where sets shine

```python
allowed = {"alice", "bob", "carol"}
print("bob" in allowed)     # Output: True
```

Testing `in` on a set is much faster than on a list when the collection is large, because a set looks the item up directly instead of scanning from the start.

### Set operations

These work like Venn diagrams. Take `a = {1, 2, 3, 4}` and `b = {3, 4, 5}`.

| Operation | Operator | Method | Result | Meaning |
| --- | --- | --- | --- | --- |
| Union | `a \| b` | `a.union(b)` | `{1, 2, 3, 4, 5}` | everything in either |
| Intersection | `a & b` | `a.intersection(b)` | `{3, 4}` | only what is in both |
| Difference | `a - b` | `a.difference(b)` | `{1, 2}` | in `a` but not in `b` |
| Symmetric difference | `a ^ b` | `a.symmetric_difference(b)` | `{1, 2, 5}` | in one but not both |
| Subset | `{1, 2} <= a` | `{1, 2}.issubset(a)` | `True` | every item of the left is in `a` |
| Disjoint | n/a | `a.isdisjoint({9})` | `True` | nothing in common |

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b)    # Output: {1, 2, 3, 4, 5}
print(a & b)    # Output: {3, 4}
print(a - b)    # Output: {1, 2}
print(a ^ b)    # Output: {1, 2, 5}
```

### Set comprehension

```python
print({x * x for x in range(5)})   # Output: {0, 1, 4, 9, 16}
```

### Practical uses

```python
# 1. Remove duplicates from a list (order is not kept)
print(list(set([1, 1, 2])))                    # Output: [1, 2]

# 2. Check whether a list has duplicates
names = ["a", "b", "a"]
print(len(names) != len(set(names)))           # Output: True

# 3. Find what two lists share
print(set([1, 2, 3]) & set([2, 3, 4]))         # Output: {2, 3}
```

### Frozenset

A `frozenset` is an immutable set. It can be used as a dictionary key or placed inside another set.

```python
fs = frozenset([1, 2])
print({fs: "ok"})            # Output: {frozenset({1, 2}): 'ok'}
```

### Why a list cannot go inside a set

Set items must be **hashable**, which roughly means immutable. A list can change, so Python refuses:

```python
# {[1, 2]}     # TypeError: unhashable type: 'list'
```

Use a tuple instead: `{(1, 2)}` works. Dictionary keys follow the same rule (Chapter 14).

**Remember:** sets have no duplicates, no order and no index, and `{}` is a dict, not a set.

**Watch out:** `set.pop()` removes an arbitrary item, not the first or last. Do not use it when you need a specific one.

## 14. Dictionaries

A dictionary (`dict`) stores data as **key-value pairs**. You look things up by a meaningful name (the key) instead of a position number, the way you look up a word in a dictionary or a contact in a phone book.

```python
person = {"name": "Alice", "age": 25, "city": "New York"}
```

The rules:

- **Keys must be unique and immutable** (strings, numbers or tuples of those). Using a list as a key raises `TypeError: unhashable type: 'list'`.
- **Values can be anything**, including lists, other dictionaries or functions.
- **Order is kept.** Since Python 3.7 a dictionary remembers the order in which keys were added.
- Dictionaries are **mutable**. Adding a key that already exists replaces its value.

### Creating a dictionary

| Way | Example |
| --- | --- |
| Curly braces (most common) | `{"name": "Alice", "age": 25}` |
| Empty | `{}` or `dict()` |
| `dict()` with keyword arguments | `dict(name="Alice", age=25)` (keys must be plain names) |
| `dict()` from pairs | `dict([("name", "Alice"), ("age", 25)])` |
| `dict(zip(keys, values))` | `dict(zip(["name", "age"], ["Bob", 30]))` gives `{'name': 'Bob', 'age': 30}` |
| Comprehension | `{x: x**2 for x in range(5)}` gives `{0: 0, 1: 1, 2: 4, 3: 9, 4: 16}` |
| `dict.fromkeys(keys, default)` | `dict.fromkeys(["a", "b", "c"], 0)` gives `{'a': 0, 'b': 0, 'c': 0}` |
| Merge with `**` | `{**d1, **d2}` |
| Merge with `\|` (Python 3.9+) | `d1 \| d2` |

```python
# Comprehension with a filter
evens_map = {x: x for x in range(10) if x % 2 == 0}
print(evens_map)   # Output: {0: 0, 2: 2, 4: 4, 6: 6, 8: 8}

# fromkeys without a default uses None
print(dict.fromkeys(["a", "b", "c"]))   # Output: {'a': None, 'b': None, 'c': None}
```

**Merging.** When both dictionaries have the same key, the value from the **right-hand** one wins.

```python
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 99, "c": 3}
print({**dict1, **dict2})   # Output: {'a': 1, 'b': 99, 'c': 3}
print(dict1 | dict2)        # Output: {'a': 1, 'b': 99, 'c': 3}   (same result)
```

**A trap with `fromkeys`.** If the default value is mutable, every key shares the same object:

```python
bad = dict.fromkeys(["a", "b"], [])
bad["a"].append(1)
print(bad)    # Output: {'a': [1], 'b': [1]}   (both changed)
```

For a separate list per key, use a comprehension: `{k: [] for k in keys}`.

### Accessing values

```python
person = {"name": "Kat", "age": 21}

print(person["name"])            # Output: Kat
print(person.get("age"))         # Output: 21
print(person.get("salary"))      # Output: None      (no error)
print(person.get("salary", 0))   # Output: 0         (your own default)
```

| Method | When the key is missing |
| --- | --- |
| `person["salary"]` | raises `KeyError: 'salary'` |
| `person.get("salary")` | returns `None` |
| `person.get("salary", 0)` | returns `0`, your default |

Use square brackets when the key **must** exist (a missing key is a bug you want to see). Use `.get()` when it is optional.

### Keys, values and items

```python
person = {"name": "Kat", "age": 21}
print(person.keys())     # Output: dict_keys(['name', 'age'])
print(person.values())   # Output: dict_values(['Kat', 21])
print(person.items())    # Output: dict_items([('name', 'Kat'), ('age', 21)])

for key, value in person.items():     # the standard way to loop over a dict
    print(f"{key}: {value}")
# Output: name: Kat
#         age: 21
```

These three return **views**: live windows onto the dictionary that update when it changes. Wrap them in `list()` if you need a fixed list. Looping with `for key in person:` gives the keys.

### Checking, counting and measuring

```python
print("name" in person)           # Output: True    (in checks KEYS)
print("Kat" in person)            # Output: False
print("Kat" in person.values())   # Output: True    (check values explicitly)
print(len(person))                # Output: 2       (number of pairs)
```

### Adding and updating

```python
person = {"name": "Kat", "age": 21}
person["age"] = 22                         # existing key: replaces the value
person["email"] = "kat@example.com"        # new key: adds a pair
person.update({"age": 23, "city": "Dhaka"})   # many at once
print(person)
# Output: {'name': 'Kat', 'age': 23, 'email': 'kat@example.com', 'city': 'Dhaka'}
```

`setdefault(key, default)` returns the value if the key exists. Otherwise it stores the default and returns it. It is handy for building groups: `groups.setdefault("fruit", []).append("apple")`.

### Removing

| Tool | What it does |
| --- | --- |
| `pop(key)` | removes the key and returns its value (`KeyError` if missing) |
| `pop(key, default)` | same, but returns `default` instead of an error |
| `popitem()` | removes and returns the **last** pair added |
| `del d[key]` | removes the key (`KeyError` if missing) |
| `clear()` | removes everything |

```python
person = {"name": "Kat", "age": 23, "email": "kat@example.com"}
print(person.pop("email"))          # Output: kat@example.com
print(person.pop("zzz", "none"))    # Output: none
del person["age"]
print(person)                       # Output: {'name': 'Kat'}
```

### Nested dictionaries

Values can be dictionaries, which is how most real data (and JSON from websites) is shaped. Chain the keys to go deeper.

```python
data = {
    "student": {
        "name": "Sam",
        "scores": {"math": 95}
    }
}

print(data["student"]["name"])            # Output: Sam
print(data["student"]["scores"]["math"])  # Output: 95

# Safe chained access: no error if a level is missing
print(data.get("student", {}).get("name"))   # Output: Sam
print(data.get("teacher", {}).get("name"))   # Output: None
```

A list of dictionaries is the usual way to hold a table of records:

```python
students = [{"name": "A", "score": 90}, {"name": "B", "score": 75}]
print([s["name"] for s in students if s["score"] > 80])   # Output: ['A']
```

### Sorting and searching a dictionary

```python
scores = {"Ann": 88, "Bob": 95, "Cy": 70}

print(sorted(scores))                                   # keys A to Z: ['Ann', 'Bob', 'Cy']
print(sorted(scores, key=scores.get, reverse=True))     # keys by value: ['Bob', 'Ann', 'Cy']
print(sorted(scores.items(), key=lambda kv: kv[1], reverse=True))
# Output: [('Bob', 95), ('Ann', 88), ('Cy', 70)]
print(max(scores, key=scores.get))                      # Output: Bob  (key with the biggest value)
print({k: v for k, v in scores.items() if v >= 80})     # Output: {'Ann': 88, 'Bob': 95}
print({v: k for k, v in scores.items()})                # swap keys and values
```

### Counting with a dictionary

This pattern counts how often each item appears:

```python
text = "to be or not to be"
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
print(freq)     # Output: {'to': 2, 'be': 2, 'or': 1, 'not': 1}
```

### Special dictionaries from the collections module

**defaultdict** creates a missing key automatically, using a function you give it to make the default value. That removes the need for `get` and `setdefault`.

```python
from collections import defaultdict

d = defaultdict(list)          # missing keys start as an empty list
d["items"].append("apple")
d["items"].append("pear")
print(dict(d))                 # Output: {'items': ['apple', 'pear']}

counts = defaultdict(int)      # missing keys start at 0
for word in "the cat the dog the end".split():
    counts[word] += 1
print(dict(counts))            # Output: {'the': 3, 'cat': 1, 'dog': 1, 'end': 1}
```

The argument must be a **callable**: `list`, `int`, `set`, `dict` or your own function, written without parentheses.

**The error in your basics06 notebook.** The notebook's `defaultdict(list)` cell shows `TypeError: first argument must be callable or None`. The notebook's last cell contains `list = [1, 2, 3, -2, -6, -4, 5]`. If that cell ran first, the name `list` points to a list of numbers instead of the built-in type, so `defaultdict` receives something that cannot be called. I reproduced exactly this error by running that assignment before `defaultdict(list)`. The fix is to rename the variable (for example `numbers`) and restart the kernel. Chapter 22 lists other names to avoid.

**OrderedDict** remembers insertion order like a normal dict, but adds methods such as `move_to_end()`:

```python
from collections import OrderedDict

od = OrderedDict([("a", 1), ("b", 2)])
od.move_to_end("a")
print(list(od.items()))   # Output: [('b', 2), ('a', 1)]
```

**Counter** is a ready-made dictionary for counting:

```python
from collections import Counter
print(Counter("banana"))                  # Output: Counter({'a': 3, 'n': 2, 'b': 1})
print(Counter("banana").most_common(1))   # Output: [('a', 3)]
```

### Copying a dictionary

`copy()` makes a shallow copy, with the same sharing rules as lists (Chapter 11). Use `copy.deepcopy()` when values are nested.

```python
scores = {"Ann": 88}
backup = scores.copy()
backup["Ann"] = 0
print(scores["Ann"])    # Output: 88   (the original is unchanged)
```

Do not add or delete keys while looping over the same dictionary. Loop over `list(d)` or `d.copy()` instead.

### Dictionaries and JSON

Data from web services usually arrives as JSON text, and the `json` module converts it to and from dictionaries:

```python
import json
print(json.dumps({"a": [1, 2], "b": None}))   # Output: {"a": [1, 2], "b": null}
text = '{"name": "Ann", "age": 30}'
print(json.loads(text)["name"])               # Output: Ann
```

**Remember:** dictionaries map unique keys to values, `.get()` avoids `KeyError`, and `.items()` gives the key and value together in a loop.

**Watch out:** `in` on a dictionary tests the **keys**, not the values.

## 15. Choosing Between List, Tuple, Set and Dictionary

Pick the collection by asking what you need to do with the data: keep order, change it, avoid duplicates, or look things up by name.

|  | List | Tuple | Set | Dictionary |
| --- | --- | --- | --- | --- |
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` | `{1, 2, 3}` | `{"a": 1}` |
| Empty | `[]` | `()` | `set()` | `{}` |
| Ordered | yes | yes | no | yes (insertion order, 3.7+) |
| Mutable | yes | **no** | yes | yes |
| Duplicates | allowed | allowed | **not allowed** | keys unique, values may repeat |
| Access by position `x[0]` | yes | yes | **no** | no (use the key: `d["a"]`) |
| Can be a dict key or set member | no | yes (if its items are immutable) | no (use `frozenset`) | no |
| Typical use | a growing, changing sequence | a fixed record or a return value | unique items, fast membership, comparing groups | named data, lookups, counting |

**Which one should I use?**

| If you need to... | Use |
| --- | --- |
| keep items in order and add, remove or sort them | list |
| store a fixed group that should never change (coordinates, RGB, a row of data) | tuple |
| remove duplicates, or check "is it in the group?" fast | set |
| find a value by a name or ID | dictionary |
| find what two groups have in common or differ in | set |
| count how many times things appear | dictionary (or `Counter`) |
| return several values from a function | tuple |
| use a group as a dictionary key | tuple (or `frozenset`) |

**Converting between them** uses the type name as a function:

```python
numbers = [3, 1, 3, 2]
print(set(numbers))             # Output: {1, 2, 3}      list to set (duplicates gone)
print(tuple(numbers))           # Output: (3, 1, 3, 2)   list to tuple
print(list({1, 2}))             # a set to a list
print(dict([("a", 1)]))         # pairs to a dict: {'a': 1}
print(list({"a": 1, "b": 2}))   # Output: ['a', 'b']   a dict gives its keys
```

**Functions that work on all of them:** `len()`, `in`, `sorted()` (always returns a list), `min()`, `max()`, `sum()` for numbers, and `for` loops.

**Remember:** list for changing sequences, tuple for fixed records, set for uniqueness, dictionary for named lookup.

## 16. Comprehensions

A comprehension builds a new list, set or dictionary from another collection in a single readable line. It replaces the common loop pattern "start with an empty collection, loop, append".

### List comprehensions

The pattern is `[expression for item in iterable if condition]`, and the `if` part is optional.

```python
# The loop way
squares = []
for x in range(5):
    squares.append(x ** 2)

# The comprehension way (same result)
squares = [x ** 2 for x in range(5)]
print(squares)    # Output: [0, 1, 4, 9, 16]
```

Read it from left to right as: "give me `x ** 2` for each `x` in `range(5)`".

**Adding a filter** keeps only the items where the condition is true:

```python
nums = [3, -1, 4, -1, 5, -9]
print([x for x in nums if x > 0])               # Output: [3, 4, 5]
print([x for x in range(10) if x % 2 == 0])     # Output: [0, 2, 4, 6, 8]
print([c.upper() for c in "abc" if c != "b"])   # Output: ['A', 'C']
```

**Changing each item** (the transformation goes at the front):

```python
fruits = ["apple", "banana", "cherry"]
print([fruit.upper() for fruit in fruits])      # Output: ['APPLE', 'BANANA', 'CHERRY']
print([int(s) for s in "1 2 3".split()])       # Output: [1, 2, 3]
```

### Where the if goes: filter or choose?

The position of `if` changes its meaning.

| Form | What the `if` does | Example | Result |
| --- | --- | --- | --- |
| `[x for x in items if cond]` | **filters**: drops items | `[x for x in range(6) if x % 2 == 0]` | `[0, 2, 4]` |
| `[a if cond else b for x in items]` | **chooses** a value for every item (needs `else`) | `["even" if x % 2 == 0 else "odd" for x in range(4)]` | `['even', 'odd', 'even', 'odd']` |

### Two loops in one comprehension

Multiple `for` parts read in the same order as nested loops:

```python
print([(x, y) for x in [1, 2] for y in "ab"])
# Output: [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]

matrix = [[1, 2], [3, 4], [5, 6]]
print([item for row in matrix for item in row])   # flatten: [1, 2, 3, 4, 5, 6]
```

A comprehension can also build a 2D grid. Using one for the inner list is exactly how you avoid the shared-row trap from Chapter 11:

```python
grid = [[0] * 3 for _ in range(3)]   # three separate rows
table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(table)    # Output: [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

The underscore `_` is a normal variable name that means "I do not need this value".

### Dictionary and set comprehensions

```python
words = ["apple", "kiwi", "fig"]

print({w: len(w) for w in words})   # dict: {'apple': 5, 'kiwi': 4, 'fig': 3}
print({len(w) for w in words})      # set:  {3, 4, 5}

scores = {"Ann": 88, "Bob": 95, "Cy": 70}
print({k: v for k, v in scores.items() if v >= 80})    # Output: {'Ann': 88, 'Bob': 95}
print({v: k for k, v in scores.items()})               # swap keys and values
```

### Generator expressions

Use parentheses instead of square brackets to get a **generator**: it produces items one at a time instead of building the whole list in memory. This is ideal when you only want to loop over the results or feed them to `sum()`, `max()`, `any()` or `all()`.

```python
g = (x * x for x in range(5))
print(type(g).__name__)   # Output: generator
print(next(g), next(g))   # Output: 0 1   (one at a time)

print(sum(x * x for x in range(5)))              # Output: 30   (no extra brackets needed)
print(any(x < 0 for x in [3, -1, 4]))            # Output: True
print(tuple(x ** 2 for x in range(5)))           # Output: (0, 1, 4, 9, 16)   (basics05 notebook)
```

A generator can be used only once. After it runs out, it gives nothing more.

### When not to use a comprehension

A comprehension should fit on one or two readable lines. Switch to a normal loop when you need several statements, error handling, or when the line would need a long explanation. Clear code beats short code.

### Comprehension vs. map and filter

You may meet `map()` and `filter()` in older code. They do the same jobs:

```python
print(list(map(lambda x: x * 2, [1, 2, 3])))      # Output: [2, 4, 6]
print(list(filter(lambda x: x > 1, [1, 2, 3])))   # Output: [2, 3]
# the comprehension forms, usually clearer:
print([x * 2 for x in [1, 2, 3]])
print([x for x in [1, 2, 3] if x > 1])
```

**Remember:** `[what to keep or change  for each item  in a collection  if a condition]`.

**Watch out:** a list comprehension builds the entire list at once. For a huge range you only need to loop over, use a generator expression with `( )`.

## 17. Functions

A function is a named, reusable block of code. You write it once with `def`, then **call** it as many times as you like. Functions remove repetition, give pieces of code a clear name, and make programs easier to test.

You have already used built-in functions: `print()`, `len()`, `type()`, `input()`, `range()`.

### Defining and calling a function

```python
def greet(name):                 # name is a parameter
    """Return a greeting for the given name."""
    return f"Hello, {name}!"

message = greet("Sam")           # "Sam" is the argument
print(message)                   # Output: Hello, Sam!
```

| Term | Meaning |
| --- | --- |
| **Parameter** | the variable name in the `def` line (`name`) |
| **Argument** | the actual value you pass when calling (`"Sam"`) |
| **Call** | using the function with parentheses: `greet("Sam")` |
| **Return value** | what the function hands back with `return` |

The function body is indented. Nothing inside runs until you call the function. Define a function **before** the line that calls it.

### return

`return` sends a value back and ends the function immediately. A function with no `return` gives back `None`.

```python
def add(a, b):
    return a + b

print(add(2, 3))        # Output: 5
print(add("a", "b"))    # Output: ab   (works with any types that support +)

def nothing():
    pass

print(nothing())        # Output: None
```

**Returning several values** actually returns one tuple (Chapter 12), which you can unpack:

```python
def stats(values):
    return min(values), max(values), sum(values) / len(values)

low, high, average = stats([2, 4, 9])
print(low, high, average)    # Output: 2 9 5.0
```

**print vs return.** `print` only shows text on screen. `return` gives a value back so the rest of the program can use it. A function that only prints cannot be used inside a calculation.

### Default values and keyword arguments

Give a parameter a default and callers may leave it out:

```python
def greet(name="friend", punct="!"):
    return f"Hello, {name}{punct}"

print(greet())                       # Output: Hello, friend!
print(greet("Sam"))                  # Output: Hello, Sam!
print(greet("Sam", "?"))             # Output: Hello, Sam?
print(greet(punct=".", name="Ann"))  # keyword arguments: any order. Output: Hello, Ann.
```

Parameters with defaults must come **after** those without.

**Danger: never use a mutable default.** A default value is created once, when the function is defined, and then shared between calls.

```python
def bad(item, bucket=[]):          # WRONG
    bucket.append(item)
    return bucket

print(bad(1))    # Output: [1]
print(bad(2))    # Output: [1, 2]   (the old list is still there!)

def good(item, bucket=None):       # RIGHT
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(good(1))   # Output: [1]
print(good(2))   # Output: [2]
```

### \*args and \*\*kwargs: any number of arguments

| Syntax | Collects | Arrives as |
| --- | --- | --- |
| `*args` | extra positional arguments | a tuple |
| `**kwargs` | extra keyword arguments | a dictionary |

```python
def total(*args):
    return sum(args)

print(total(1, 2, 3))    # Output: 6
print(total())           # Output: 0

def show(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}={value}")

show(a=1, b=2)           # Output: a=1  then  b=2
```

The names `args` and `kwargs` are only conventions. The stars do the work.

The stars also work when **calling**, to spread a list or dictionary into arguments:

```python
numbers = [1, 2, 3]
print(total(*numbers))        # same as total(1, 2, 3). Output: 6

options = {"name": "Zed", "punct": "."}
print(greet(**options))       # same as greet(name="Zed", punct="."). Output: Hello, Zed.
```

When a signature mixes them, the order is: normal parameters, defaults, `*args`, keyword-only parameters, then `**kwargs`. Parameters after `*args` can only be passed by name.

### Scope: where a variable lives

A variable created inside a function is **local**: it exists only while the function runs. Python looks for a name in this order: local, then enclosing functions, then global, then built-in.

```python
x = "global"

def f():
    x = "local"      # a new, separate variable
    return x

print(f(), x)        # Output: local global   (the global was not touched)
```

To change a global from inside a function, declare it with `global`. To change a variable of an enclosing function, use `nonlocal`:

```python
counter = 0
def inc():
    global counter
    counter += 1

inc(); inc()
print(counter)       # Output: 2
```

Prefer passing values in and returning results. Functions that depend on global variables are hard to test and understand.

### Do arguments change the original?

Python passes a reference to the object (see Chapter 11):

```python
def modify(items):
    items.append(99)    # changes the caller's list: lists are mutable

my_list = [1]
modify(my_list)
print(my_list)          # Output: [1, 99]

def reassign(n):
    n += 1              # numbers are immutable, so n is a new local value
    return n

value = 5
reassign(value)
print(value)            # Output: 5   (unchanged)
```

### Lambda: tiny one-line functions

`lambda parameters: expression` makes an unnamed function with a single expression. It is mostly used as a `key` for sorting.

```python
square = lambda x: x * x
print(square(4))                                        # Output: 16

pairs = [(1, "b"), (2, "a")]
print(sorted(pairs, key=lambda p: p[1]))                # Output: [(2, 'a'), (1, 'b')]
```

For anything longer than one expression, write a normal `def`.

### Functions are values

You can pass a function to another function, like any other value:

```python
def apply(fn, value):
    return fn(value)

print(apply(str.upper, "hi"))   # Output: HI
print(apply(len, [1, 2]))       # Output: 2
```

### Docstrings and type hints

A **docstring** (a triple-quoted string as the first line of the body) documents what the function does. The Python tutorial's convention is a one-line summary that starts with a capital letter and ends with a period. Type hints say what types are expected. Python does not enforce them, but editors use them to catch mistakes.

```python
def is_even(n: int) -> bool:
    """Return True if n is even."""
    return n % 2 == 0

print(is_even(4))             # Output: True
print(is_even.__doc__)        # Output: Return True if n is even.
```

### Recursion

A function can call itself. Every recursive function needs a **base case** that stops the calls.

```python
def factorial(n):
    if n <= 1:               # base case
        return 1
    return n * factorial(n - 1)

print(factorial(5))          # Output: 120
```

A loop is usually simpler and faster. Python also limits how deep the calls can go (about 1,000 levels by default).

### Useful built-in functions

| Function | Does | Example | Result |
| --- | --- | --- | --- |
| `abs(x)` | absolute value | `abs(-3)` | `3` |
| `round(x, n)` | rounds to `n` decimals | `round(3.14159, 2)` | `3.14` |
| `pow(a, b)` | power | `pow(2, 5)` | `32` |
| `divmod(a, b)` | quotient and remainder | `divmod(17, 5)` | `(3, 2)` |
| `len(x)` | number of items | `len("abc")` | `3` |
| `max(...)`, `min(...)` | largest, smallest | `max(1, 5, 3)` | `5` |
| `sum(items)` | total | `sum([1, 2])` | `3` |
| `sorted(items)` | new sorted list | `sorted("bca")` | `['a', 'b', 'c']` |
| `reversed(items)` | items backward | `list(reversed([1, 2]))` | `[2, 1]` |
| `isinstance(x, t)` | type check | `isinstance(3, int)` | `True` |
| `callable(x)` | can it be called? | `callable(len)` | `True` |
| `help(x)` | shows documentation | `help(len)` | prints help text |

In Jupyter, put a `?` after a name (for example `len?`) to see its documentation.

**Remember:** `def` defines it, parentheses call it, `return` gives a value back, and a function with no `return` gives `None`.

**Watch out:** `result = my_list.sort()` and `result = print("hi")` both give `None`, because those functions change or show things but return nothing.

## 18. Modules, Packages and the Standard Library

A **module** is a Python file full of ready-made functions and values. A **package** is a folder of modules. Python ships with a large **standard library** of modules (the "batteries included" idea from Chapter 1), and anyone can install more.

You have already used some in these notes: `copy`, `itertools`, `collections` and `json`.

### Importing

| Style | Example | You then write |
| --- | --- | --- |
| Import the whole module | `import math` | `math.sqrt(16)` |
| Import with a short alias | `import numpy as np` | `np.array(...)` |
| Import specific names | `from math import sqrt, pi` | `sqrt(16)` |
| Import a name under another name | `from math import sqrt as root` | `root(9)` |
| Import everything (avoid) | `from math import *` | can silently overwrite your own names |

Put imports at the top of the file. Use `dir(math)` to list what a module offers and `help(math.sqrt)` to read about one item.

### math: numbers and geometry

```python
import math

print(math.sqrt(16))        # Output: 4.0
print(math.pi)              # Output: 3.141592653589793
print(math.ceil(2.1))       # Output: 3     (round up)
print(math.floor(2.9))      # Output: 2     (round down)
print(math.factorial(5))    # Output: 120
print(math.gcd(12, 18))     # Output: 6     (greatest common divisor)
print(math.log10(1000))     # Output: 3.0
print(math.isclose(0.1 + 0.2, 0.3))   # Output: True  (the safe way to compare floats)
```

### random: unpredictable choices

```python
import random

random.randint(1, 10)              # a whole number from 1 to 10, both ends included
random.choice(["a", "b", "c"])     # one random item
random.random()                    # a float from 0.0 up to (not including) 1.0

items = [1, 2, 3, 4, 5]
random.shuffle(items)              # shuffles the list in place
random.sample(range(10), 3)        # 3 different items
random.seed(42)                    # makes the sequence repeatable (useful for testing)
```

The values change each run unless you call `seed()` first. Never use `random` for passwords. Use the `secrets` module for that.

### datetime: dates and times

```python
from datetime import date, datetime, timedelta

d = date(2026, 12, 9)
print(d)                            # Output: 2026-12-09
print(d.year, d.month, d.day)       # Output: 2026 12 9
print(d.strftime("%d %B %Y"))       # Output: 09 December 2026
print(d.strftime("%A"))             # Output: Wednesday
print(d + timedelta(days=30))       # Output: 2027-01-08
print((date(2026, 12, 25) - d).days)   # Output: 16   (days between two dates)

t = datetime(2026, 12, 9, 14, 35)
print(t.strftime("%H:%M"))          # Output: 14:35
print(datetime.strptime("09/12/2026", "%d/%m/%Y").date())   # text to date: 2026-12-09
print(datetime.now())               # the current date and time
print(date.today())                 # today's date
```

| Code | Meaning | Code | Meaning |
| --- | --- | --- | --- |
| `%Y` | 4-digit year | `%H` | hour (24-hour) |
| `%m` | month number | `%M` | minute |
| `%d` | day of month | `%S` | second |
| `%B` | month name | `%A` | weekday name |

### statistics, string and decimal

```python
import statistics
print(statistics.mean([1, 2, 3, 4]))     # Output: 2.5
print(statistics.median([1, 3, 2]))      # Output: 2
print(statistics.mode([1, 2, 2, 3]))     # Output: 2

import string
print(string.ascii_lowercase[:5], string.digits)   # Output: abcde 0123456789

from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))   # Output: 0.3   (exact, unlike floats)
```

### collections and itertools

Both appeared in earlier chapters:

```python
from collections import Counter, defaultdict, deque, namedtuple, OrderedDict

q = deque([1, 2, 3])
q.append(4)
print(q.popleft(), list(q))     # Output: 1 [2, 3, 4]   (fast removal from the front)

import itertools
print(list(itertools.combinations([1, 2, 3], 2)))   # [(1, 2), (1, 3), (2, 3)]
print(list(itertools.permutations([1, 2, 3], 2))[:3])   # [(1, 2), (1, 3), (2, 1)]
print(list(itertools.product("ab", [1, 2])))       # [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
print(list(itertools.chain([1], [2, 3])))          # [1, 2, 3]
```

### os, sys and pathlib: your computer

```python
from pathlib import Path

p = Path("reports") / "summary.txt"      # builds a path correctly on any system
print(p.name, p.suffix)                  # Output: summary.txt .txt
print(Path("notes.txt").exists())        # does the file exist?

import os, sys
print(os.getcwd())                       # the current working folder
print(sys.version)                       # the Python version you are running
```

### json: reading and writing web data

```python
import json
text = '{"name": "Ann", "scores": [90, 85]}'
data = json.loads(text)          # text to dictionary
print(data["scores"][0])         # Output: 90
print(json.dumps(data))          # dictionary back to text
```

### Installing other people's packages with pip

Packages that are not in the standard library come from the Python Package Index (PyPI) and are installed from a terminal. In a Jupyter notebook, put a `%` in front to run it in the notebook's own Python.

```text
pip install requests          # in a terminal
%pip install requests         # inside a Jupyter cell
```

Common packages to learn next: `requests` (download web pages and APIs), `pandas` (tables and data analysis), `numpy` (fast numbers and arrays), `matplotlib` (charts) and `flask` or `django` (web apps).

Good practice is to give each project its own **virtual environment**, so one project's packages do not clash with another's:

```text
python -m venv .venv
source .venv/bin/activate         # macOS and Linux
.venv\Scripts\activate            # Windows
pip install requests
```

### Writing your own module

Any `.py` file is a module. Save this as `tools.py`:

```python
# tools.py
def double(n):
    return n * 2

if __name__ == "__main__":      # runs only when you execute this file directly
    print(double(21))           # Output: 42
```

Then, from another file in the same folder: `import tools` and `tools.double(5)` gives `10`. The `if __name__ == "__main__":` line keeps test code from running when the file is imported.

**Remember:** `import` first, then use `module.name`. Look in the standard library before writing code yourself.

**Watch out:** do not name your own file after a module you import. A file called `random.py` or `math.py` will be imported instead of the real one and break your program.

## 19. Errors and Exceptions

Every programmer sees errors constantly. Python reports two kinds:

| Kind | When it appears | Example |
| --- | --- | --- |
| **Syntax error** | before the program runs: the code is written wrongly | `print("hi"` (missing bracket) |
| **Exception** | while the program runs: valid code hits a problem | `10 / 0` |

An exception that nothing handles stops the program and prints a **traceback**. Read it from the bottom: the last line names the error type and message, and the lines above show where it happened.

### The errors you will meet most

| Error | Typical cause | Example |
| --- | --- | --- |
| `SyntaxError` | invalid code, missing colon or bracket | `if x == 1` with no colon |
| `IndentationError` | wrong or missing indentation | a block with no indented body |
| `NameError` | a name that does not exist (typo, or used before defined) | `print(undefined_name)` |
| `TypeError` | the wrong type for an operation | `"a" + 1`, `len(5)` |
| `ValueError` | right type, unusable value | `int("abc")` |
| `IndexError` | a list position that does not exist | `[1, 2, 3][5]` |
| `KeyError` | a dictionary key that does not exist | `{"a": 1}["b"]` |
| `AttributeError` | the object has no such attribute or method | `"abc".foo()` |
| `ZeroDivisionError` | dividing by zero | `10 / 0` |
| `FileNotFoundError` | the file path is wrong | `open("missing.txt")` |
| `ModuleNotFoundError` | importing something not installed | `import not_a_module` |

The exact message text can differ slightly between Python versions. These examples come from Python 3.13:

```text
ValueError: invalid literal for int() with base 10: 'abc'
ZeroDivisionError: division by zero
IndexError: list index out of range
KeyError: 'b'
TypeError: can only concatenate str (not "int") to str
NameError: name 'undefined_name' is not defined
AttributeError: 'str' object has no attribute 'foo'
```

### try and except: handling an error

Put the risky code in `try`. If an exception occurs there, Python jumps to the matching `except` block instead of crashing.

```python
try:
    number = int(input("Enter a number: "))
    print(10 / number)
except ValueError:
    print("That was not a number.")
except ZeroDivisionError:
    print("You cannot divide by zero.")
```

- Name the **specific** exception you expect. Catching too much hides real bugs.
- Several exceptions can share one handler: `except (ValueError, TypeError):`.
- `except ValueError as err:` stores the exception object so you can print `err`.

### else and finally

```python
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    else:
        print("Division worked")     # runs only if NO exception happened
        return result
    finally:
        print("done")                # ALWAYS runs, error or not

print(divide(10, 2))
# Output: Division worked
#         done
#         5.0
print(divide(1, 0))
# Output: Cannot divide by zero
#         done
#         None
```

| Block | Runs when |
| --- | --- |
| `try` | always first |
| `except` | an exception of that type happened in `try` |
| `else` | `try` finished with no exception |
| `finally` | always last, whatever happened (used to clean up: close files, release resources) |

According to the [Python tutorial](https://docs.python.org/3/tutorial/errors.html), keep only the code that can raise the expected error inside `try`, and put the success path in `else`, so unrelated errors are not caught by accident.

### A practical pattern: validate input

```python
while True:
    text = input("Age: ")
    try:
        age = int(text)
    except ValueError:
        print("Please type a whole number.")
    else:
        break
print(f"You are {age}.")
```

This keeps asking until the conversion works, which fixes the crash from Chapter 8.

### raise: creating your own errors

Use `raise` when your code detects a problem it cannot fix:

```python
def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age

try:
    set_age(-1)
except ValueError as e:
    print("Error:", e)       # Output: Error: age cannot be negative
```

A bare `raise` inside an `except` block re-raises the current error. You can define your own error type by subclassing `Exception`:

```python
class InsufficientFunds(Exception):
    pass

# raise InsufficientFunds("balance too low")
```

`assert condition, "message"` raises `AssertionError` when the condition is false. It is meant for catching your own mistakes while developing.

### Exception families

Exceptions form a family tree, and `except` also catches the child types. For example `ZeroDivisionError` is a kind of `ArithmeticError`, and `KeyError` and `IndexError` are kinds of `LookupError`. All normal errors inherit from `Exception`.

### Do not do this

```python
try:
    do_something()
except:            # a bare except hides every error, even Ctrl+C
    pass           # and silently ignores the problem
```

If you must catch broadly, catch `Exception`, then print or log the error and re-raise it.

### Debugging checklist

1. Read the **last line** of the traceback first.
2. Find the line number it points to, and the line above it too.
3. Add `print()` calls (or `print(type(x), x)`) to see actual values.
4. Reproduce the problem in the smallest possible example.
5. In Jupyter, **Restart and Run All** to rule out stale variables from earlier cells.

**Remember:** `try` the risky code, `except` the specific error, `else` for success, and `finally` for cleanup.

**Watch out:** never write a bare `except: pass`. It makes bugs invisible.

## 20. Working with Files

Programs forget everything when they stop. Files let them save data and read it back later. The main tool is `open()`, and the safe way to use it is a `with` block.

### Opening a file: the with statement

```python
with open("demo.txt", "w") as f:     # "w" = write (creates or overwrites the file)
    f.write("line one\n")
    f.write("line two\n")
# the file is closed automatically here, even if an error occurred
```

The `with` block closes the file for you. Without it you must call `f.close()` yourself, and forgetting can lose data. The `\n` is a new-line character: `write()` does not add one for you.

| Mode | Meaning | If the file exists | If it does not exist |
| --- | --- | --- | --- |
| `"r"` (default) | read | opens it | `FileNotFoundError` |
| `"w"` | write | **erases it** and starts fresh | creates it |
| `"a"` | append | adds to the end | creates it |
| `"x"` | create only | `FileExistsError` | creates it |
| `"r+"` | read and write | opens it | `FileNotFoundError` |
| add `"b"` (`"rb"`, `"wb"`) | binary mode, for images and other non-text files |  |  |

### Reading

```python
with open("demo.txt") as f:
    print(repr(f.read()))        # whole file as one string: 'line one\nline two\n'

with open("demo.txt") as f:
    print(f.readline())          # one line at a time

with open("demo.txt") as f:
    print(f.readlines())         # a list of lines: ['line one\n', 'line two\n']

with open("demo.txt") as f:
    for line in f:               # the best way for big files: one line at a time
        print(line.rstrip())     # rstrip() removes the trailing newline
# Output: line one
#         line two
```

### Writing and appending

```python
with open("demo.txt", "a") as f:           # "a" keeps what is already there
    f.write("line three\n")

with open("demo.txt", "w", encoding="utf-8") as f:
    f.writelines(["a\n", "b\n"])          # writes a list of strings (add \n yourself)
```

Always pass `encoding="utf-8"` for text files so that accented letters, Bangla, Arabic and emoji are saved the same way on every computer.

### The Path object: a modern way to handle file names

```python
from pathlib import Path

p = Path("note.txt")
p.write_text("hello\n", encoding="utf-8")
print(p.read_text(encoding="utf-8"))   # Output: hello
print(p.exists())                      # Output: True
p.unlink()                             # deletes the file
print(p.exists())                      # Output: False
```

### Handling a missing file

```python
try:
    with open("nope.txt") as f:
        data = f.read()
except FileNotFoundError:
    print("That file does not exist.")
```

### CSV and JSON files

Two formats appear everywhere. Both have standard-library modules.

```python
import csv, json

# Write a CSV file (a table)
with open("people.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age"])
    writer.writerow(["Ann", 30])
    writer.writerow(["Bob", 25])

# Read it back as dictionaries, one per row
with open("people.csv", newline="") as f:
    for row in csv.DictReader(f):
        print(row)
# Output: {'name': 'Ann', 'age': '30'}
#         {'name': 'Bob', 'age': '25'}      (note: numbers come back as text)

# Write and read JSON (nested data, Chapter 14)
with open("data.json", "w") as f:
    json.dump({"a": [1, 2]}, f)
with open("data.json") as f:
    print(json.load(f))          # Output: {'a': [1, 2]}
```

### Where is my file?

A relative name like `"demo.txt"` is looked up in the **current working folder**. In Jupyter that is usually the folder containing the notebook. Check with `import os; print(os.getcwd())`.

### Example: count the words in a file

```python
with open("story.txt", encoding="utf-8") as f:
    text = f.read()

words = text.lower().split()
print(len(words), "words")
from collections import Counter
print(Counter(words).most_common(3))     # the 3 most frequent words
```

**Remember:** use `with open(...)`, choose the mode (`r`, `w`, `a`) on purpose, and add `\n` yourself when writing lines.

**Watch out:** mode `"w"` erases an existing file the moment you open it, before you write anything.

## 21. Object-Oriented Basics: Classes and Objects

So far you have used objects without naming them: every string, list and dictionary is an **object** with its own data and methods (`"hi".upper()`, `[1].append(2)`). A **class** is the blueprint you write to make your own kinds of objects.

| Term | Meaning | Real-world picture |
| --- | --- | --- |
| **Class** | a blueprint that describes a kind of thing | the plan for a house |
| **Object** (instance) | one thing built from the blueprint | one actual house |
| **Attribute** | a variable stored on the object | the house's color |
| **Method** | a function that belongs to the object | "open the door" |

### Your first class

```python
class Dog:
    species = "Canis familiaris"        # class attribute: shared by all dogs

    def __init__(self, name, age):      # runs automatically when a Dog is created
        self.name = name                # instance attributes: different for each dog
        self.age = age

    def bark(self):                     # a method
        return f"{self.name} says Woof!"

    def birthday(self):
        self.age += 1

rex = Dog("Rex", 3)        # create an object
print(rex.bark())          # Output: Rex says Woof!
print(rex.age)             # Output: 3
rex.birthday()
print(rex.age)             # Output: 4
print(rex.species)         # Output: Canis familiaris

fido = Dog("Fido", 5)      # a second, independent object
print(fido.name, rex.name) # Output: Fido Rex
```

What is going on:

- `__init__` is the **constructor**. Python calls it when you write `Dog("Rex", 3)`.
- `self` is the object itself. Every method receives it as its first parameter, and you use it to reach the object's own data (`self.name`). You do **not** pass it when calling: `rex.bark()` does that for you.
- Class names use PascalCase (Chapter 3), and attribute names use snake\_case.

### Printing an object

By default, `print(rex)` shows an unhelpful memory address. Define `__str__` (for people) and `__repr__` (for programmers and debugging):

```python
class Dog:
    def __init__(self, name, age):
        self.name, self.age = name, age
    def __str__(self):
        return f"Dog({self.name}, {self.age})"
    def __repr__(self):
        return f"Dog(name={self.name!r}, age={self.age})"

rex = Dog("Rex", 4)
print(rex)        # Output: Dog(Rex, 4)
print([rex])      # Output: [Dog(name='Rex', age=4)]
```

Methods whose names start and end with double underscores are called **special methods**. Python calls them for you in particular situations: `__init__` on creation, `__str__` for `print`, `__len__` for `len()`, `__eq__` for `==`.

### Inheritance: reusing a class

A **child** class takes everything from a **parent** class and can add to it or change it.

```python
class Puppy(Dog):                       # Puppy inherits from Dog
    def __init__(self, name):
        super().__init__(name, 0)       # call the parent's __init__

    def bark(self):                     # override the parent's method
        return f"{self.name} says Yip!"

bit = Puppy("Bit")
print(bit.bark())                       # Output: Bit says Yip!
print(bit.age)                          # Output: 0
print(isinstance(bit, Dog))             # Output: True   (a Puppy is also a Dog)
```

Two different classes can offer the same method name, and code that calls the method works with either. This is called **polymorphism**:

```python
class Cat:
    def speak(self): return "Meow"
class Duck:
    def speak(self): return "Quack"

print([animal.speak() for animal in (Cat(), Duck())])   # Output: ['Meow', 'Quack']
```

### Protecting data: the underscore convention and properties

Python has no strictly private attributes. By convention a leading underscore (`_balance`) means "internal, please do not touch directly". A **property** lets you expose a value as read-only or add checks:

```python
class Account:
    def __init__(self, balance=0):
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount

    @property
    def balance(self):                  # read it like an attribute: acct.balance
        return self._balance

acct = Account()
acct.deposit(50)
print(acct.balance)                     # Output: 50
# acct.balance = 1                      # AttributeError: the property has no setter
```

The `@property` line is a **decorator**: a line starting with `@` that modifies the function beneath it.

### Class attributes vs instance attributes

```python
class Counter2:
    count = 0                  # one value shared by the whole class
    def __init__(self):
        Counter2.count += 1

Counter2(); Counter2()
print(Counter2.count)          # Output: 2
```

Never give a class attribute a mutable value such as `[]` expecting each object to get its own copy. All objects would share one list. Create it inside `__init__` instead (`self.items = []`).

### Dataclasses: less typing for simple data holders

When a class mainly stores data, `@dataclass` writes `__init__`, `__repr__` and `==` for you:

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int = 0

print(Point(1, 2))                  # Output: Point(x=1, y=2)
print(Point(1, 2) == Point(1, 2))   # Output: True
print(Point(3))                     # Output: Point(x=3, y=0)
```

### Handy tools for objects

```python
print(hasattr(rex, "name"))          # Output: True
print(getattr(rex, "zzz", "none"))   # Output: none  (a default if missing)
print(type(rex).__name__)            # Output: Dog
```

**Remember:** a class is the blueprint, an object is one thing built from it, `self` is that object inside its methods, and `__init__` sets it up.

**Watch out:** forgetting `self` in a method definition, as in `def bark():`, gives `TypeError: Dog.bark() takes 0 positional arguments but 1 was given`.

## 22. Common Mistakes and Pitfalls

Almost every beginner hits the same traps. Knowing them in advance saves hours. Each row shows the mistake, what you will see, and the fix.

### Syntax and typing mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| `if x = 5:` (one `=`) | `SyntaxError: invalid syntax. Maybe you meant '==' ...` | `=` assigns, `==` compares |
| missing `:` after `if`, `for`, `def`, `while` | `SyntaxError` | add the colon |
| wrong or mixed indentation | `IndentationError` or `TabError` | 4 spaces everywhere |
| `Print("hi")` or `Name` vs `name` | `NameError` | Python is case-sensitive |
| unclosed bracket or quote | `SyntaxError` on that line or the next | match every `(`, `[`, `{` and quote |
| `def bark():` inside a class (no `self`) | `TypeError: Dog.bark() takes 0 positional arguments but 1 was given` | `def bark(self):` |

### Data-type mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| using `input()` as a number | `input("5") + input("5")` gives `"55"` | wrap in `int()` or `float()` |
| `"Age: " + 30` | `TypeError` | f-string, or `str(30)` |
| `(5)` expecting a tuple | it is just the number 5 | `(5,)` |
| `{}` expecting an empty set | it is an empty dictionary | `set()` |
| `7 / 2` expecting 3 | gives `3.5` | `7 // 2` for whole-number division |
| `0.1 + 0.2 == 0.3` | `False`, because floats are approximate | `math.isclose(0.1 + 0.2, 0.3)` |
| `round(2.5)` expecting 3 | gives `2`: Python rounds halves to the nearest even number | use `decimal` for exact money rounding |
| `int(-3.9)` expecting -4 | gives `-3` (cuts toward zero) | `math.floor(-3.9)` gives `-4` |
| sorting `["10", "9", "100"]` | text order: `['10', '100', '9']` | convert to numbers first |
| sorting mixed-case words | capitals come first: `['Apple', 'banana', 'cherry']` | `key=str.lower` |
| `bool("False")` | `True`, because the string is not empty | compare text: `answer == "yes"` |

### List, dictionary and string mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| `b = a` for lists or dicts | both names point to the same object | `b = a.copy()` or `copy.deepcopy(a)` |
| `[[0] * 3] * 3` | three references to one row | `[[0] * 3 for _ in range(3)]` |
| `a = a.sort()` | `a` becomes `None` | `a.sort()` alone, or `a = sorted(a)` |
| removing items while looping | `for n in nums: nums.remove(n) on [2, 4, 6]` leaves `[4]` | build a new list with a comprehension |
| `text.upper()` on its own line | nothing changes, strings are immutable | `text = text.upper()` |
| `items.append(x)` and then using the result | `append` returns `None` | use `items` itself |
| `"a" in my_dict` meaning a value | `in` checks keys | `"a" in my_dict.values()` |
| `my_dict["missing"]` | `KeyError` | `.get("missing")` |
| my\_`list[5]` past the end | `IndexError` | check `len()` first |
| `range(5)` expecting 1 to 5 | gives 0 to 4 | `range(1, 6)` |
| a slice `a[1:4]` expecting 4 included | the stop is excluded | `a[1:5]` |

### Function mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| `def f(x, bucket=[])` | the list is shared across calls | `bucket=None`, then create it inside (Chapter 17) |
| forgetting `return` | the function gives back `None` | add `return` |
| `print` instead of `return` | the result cannot be reused | `return` the value, print outside |
| changing a global without `global` | creates a new local variable instead | pass values in and return results |
| calling before defining | `NameError` | define the function above the call |
| `f` instead of `f()` | you get the function object, not its result | add the parentheses |

### Naming mistakes: do not shadow built-ins

If you name a variable after a built-in, you replace it in that notebook. This is the cause of the error in your basics06 notebook (Chapter 14):

```python
list = [1, 2, 3]            # now `list` is a variable, not the built-in type!
names = list("abc")         # TypeError: 'list' object is not callable
```

```python
sum = 10
print(sum([1, 2]))          # TypeError: 'int' object is not callable
```

Names to avoid as your own variables: `list`, `dict`, `set`, `tuple`, `str`, `int`, `float`, `bool`, `sum`, `min`, `max`, `len`, `input`, `print`, `type`, `id`, `all`, `any`, `sorted`, `range`, `open`, `file`, `next`, `iter`. Use descriptive names like `numbers`, `total`, `scores` instead.

If it already happened, run `del list` to restore the built-in, or restart the kernel.

### Jupyter notebook mistakes

- **Cells share memory and run in any order.** A cell can work only because you ran another cell earlier. A saved notebook can then fail when run from the top. Before sharing, use **Restart Kernel and Run All** to check that it works in order.
- **Reassigned variables carry over.** If `a` was a string in cell 3 and a list in cell 5, cell 4 may behave differently depending on what you ran last.
- **Output is only what the last expression returns.** If you want to see several values, `print()` each one.
- **Deleted cells are not deleted from memory.** A variable from a cell you removed still exists until the kernel restarts.

### A fix-it checklist for your own code

When something does not work:

1. Read the last line of the error.
2. Print the type and value of each variable involved: `print(type(x), x)`.
3. Check whether you are mixing text and numbers.
4. Check for a shadowed built-in (`list`, `sum`, `max`).
5. Restart the kernel and run all cells from the top.

### Notes on your six notebooks

While reading your notebooks, these are the small things worth fixing so the notebooks stay reliable as study material:

| Notebook | Where | What I found | Suggested fix |
| --- | --- | --- | --- |
| basics06 | last cell, and the `defaultdict(list)` cell | `list = [1,2,3,-2,-6,-4,5]` replaces the built-in and causes `TypeError: first argument must be callable or None` | rename to `numbers`, restart the kernel, re-run |
| basics06 | the OrderedDict cell and every cell after it | no execution count, so no output was saved for them | run them to see results |
| basics05 | namedtuple cell | the comment says `# Output: 10 20`, but the cell prints `10 20 30` | correct the comment |
| basics05 | first markdown cell | the closing tag is written `</duv>` | change to `</div>` |
| basics01 | the markdown cell above the variables example | its heading repeats "Print Without a New Line" | rename it "Variables" |
| basics01 and basics02 | headings and text | typos: "funtion" (should be function) and "Python Stirng" (should be String) | correct the spelling |
| basics02 | escape-character table | lists `\'` but not `\"`, which the example below it uses | add `\"` double quote |
| basics03 | operator sections | the arithmetic, comparison, logical and identity operators have tables but no runnable code, and the last code cell is empty | add examples (Chapter 5 has them) |

**Remember:** most bugs are small. Read the error, check your assumptions about types, and run a clean notebook from the top.

**Watch out:** if a program suddenly fails with `'something' object is not callable`, you have almost certainly overwritten a built-in name or a function with a variable.

## 23. Practice Exercises with Answers

Try each exercise on your own first, then open the answer to compare. Many problems have more than one correct solution, so a different answer that works is fine. Every answer below was run in Python 3.13 and the printed result is shown.

### Chapters 2 to 6: basics, variables, operators

- 1\. Print "Sam" and "Dhaka" on two separate lines using a single print() call.

  ```python
  print("Sam", "Dhaka", sep="\n")
  # Output: Sam
  #         Dhaka
  ```
- 2\. Swap the values of a = 3 and b = 8 without a third variable.

  ```python
  a, b = 3, 8
  a, b = b, a
  print(a, b)    # Output: 8 3
  ```
- 3\. Calculate the area of a circle with radius 5 and print it with 2 decimal places.

  ```python
  import math
  r = 5
  print(f"{math.pi * r ** 2:.2f}")    # Output: 78.54
  ```
- 4\. Convert 250 minutes into hours and minutes.

  ```python
  hours, minutes = divmod(250, 60)
  print(f"{hours} h {minutes} min")    # Output: 4 h 10 min
  ```
- 5\. Use a one-line conditional expression to print "even" or "odd" for n = 7.

  ```python
  n = 7
  print("even" if n % 2 == 0 else "odd")    # Output: odd
  ```

### Chapter 7: strings

- 6\. Write a function that tells whether a phrase is a palindrome, ignoring spaces and capitals.

  ```python
  def is_palindrome(text):
      text = text.lower().replace(" ", "")
      return text == text[::-1]
  
  print(is_palindrome("Never odd or even"))   # Output: True
  print(is_palindrome("Python"))              # Output: False
  ```
- 7\. Count the vowels in "Programming is fun".

  ```python
  text = "Programming is fun"
  print(sum(1 for ch in text.lower() if ch in "aeiou"))   # Output: 5
  ```
- 8\. Turn " hello world " into "Hello World" (no extra spaces).

  ```python
  print(" ".join("  hello   world  ".split()).title())   # Output: Hello World
  ```

  `split()` with no argument splits on any run of spaces and drops the empty ends, and `join` glues the words back with single spaces.
- 9\. Print 1234567.891 as money: $1,234,567.89.

  ```python
  print(f"${1234567.891:,.2f}")    # Output: $1,234,567.89
  ```
- 10\. Encrypt "Hello, World!" with a Caesar shift of 3 (each letter moves 3 places along the alphabet).

  ```python
  def caesar(text, shift):
      out = []
      for ch in text:
          if ch.isalpha():
              base = ord("A") if ch.isupper() else ord("a")
              out.append(chr((ord(ch) - base + shift) % 26 + base))
          else:
              out.append(ch)
      return "".join(out)
  
  secret = caesar("Hello, World!", 3)
  print(secret)                  # Output: Khoor, Zruog!
  print(caesar(secret, -3))      # Output: Hello, World!
  ```

### Chapters 9 and 10: decisions and loops

- 11\. Write a function that turns a score into a grade: 90+ is A, 80+ is B, 70+ is C, otherwise F.

  ```python
  def grade(score):
      if score >= 90:
          return "A"
      if score >= 80:
          return "B"
      if score >= 70:
          return "C"
      return "F"
  
  print([grade(s) for s in (95, 82, 71, 40)])   # Output: ['A', 'B', 'C', 'F']
  ```
- 12\. Find the sum of all numbers below 100 that are multiples of 3 or 5.

  ```python
  total = 0
  for n in range(1, 100):
      if n % 3 == 0 or n % 5 == 0:
          total += n
  print(total)    # Output: 2318
  ```
- 13\. Print the 7 times table from 1 to 5 in the form "7 x 3 = 21".

  ```python
  for i in range(1, 6):
      print(f"7 x {i} = {7 * i}")
  # Output: 7 x 1 = 7
  #         7 x 2 = 14
  #         7 x 3 = 21
  #         7 x 4 = 28
  #         7 x 5 = 35
  ```
- 14\. Print the prime numbers below 30.

  ```python
  for n in range(2, 30):
      for d in range(2, int(n ** 0.5) + 1):
          if n % d == 0:
              break
      else:
          print(n, end=" ")
  # Output: 2 3 5 7 11 13 17 19 23 29
  ```

  The loop `else` runs only when no divisor was found (Chapter 10).
- 15\. Convert 0, 20 and 40 degrees Celsius to Fahrenheit and print each pair.

  ```python
  for c in range(0, 41, 20):
      print(c, c * 9 / 5 + 32)
  # Output: 0 32.0
  #         20 68.0
  #         40 104.0
  ```

### Chapters 11 to 14: lists, tuples, sets, dictionaries

- 16\. Find the second-largest distinct value in \[4, 9, 1, 9, 7\].

  ```python
  values = [4, 9, 1, 9, 7]
  print(sorted(set(values))[-2])    # Output: 7
  ```
- 17\. Remove duplicates from \[3, 1, 3, 2, 1\] but keep the original order.

  ```python
  print(list(dict.fromkeys([3, 1, 3, 2, 1])))    # Output: [3, 1, 2]
  ```
- 18\. Rotate \[1, 2, 3, 4, 5\] left by 2 places.

  ```python
  items = [1, 2, 3, 4, 5]
  k = 2
  print(items[k:] + items[:k])    # Output: [3, 4, 5, 1, 2]
  ```
- 19\. Find the items that two lists share: \[1, 2, 3, 4\] and \[3, 4, 5\].

  ```python
  print(sorted(set([1, 2, 3, 4]) & set([3, 4, 5])))    # Output: [3, 4]
  ```
- 20\. Count how often each word appears in "to be or not to be".

  ```python
  from collections import Counter
  print(Counter("to be or not to be".split()))
  # Output: Counter({'to': 2, 'be': 2, 'or': 1, 'not': 1})
  ```
- 21\. Swap the keys and values of {"a": 1, "b": 2}.

  ```python
  d = {"a": 1, "b": 2}
  print({v: k for k, v in d.items()})    # Output: {1: 'a', 2: 'b'}
  ```
- 22\. Merge {"a": 1, "b": 2} and {"b": 3, "c": 4}, adding the values of keys they share.

  ```python
  d1 = {"a": 1, "b": 2}
  d2 = {"b": 3, "c": 4}
  merged = dict(d1)
  for key, value in d2.items():
      merged[key] = merged.get(key, 0) + value
  print(merged)    # Output: {'a': 1, 'b': 5, 'c': 4}
  ```
- 23\. Group the words \["hi", "yo", "cat", "dog", "bird"\] by their length.

  ```python
  from collections import defaultdict
  
  groups = defaultdict(list)
  for word in ["hi", "yo", "cat", "dog", "bird"]:
      groups[len(word)].append(word)
  print(dict(groups))    # Output: {2: ['hi', 'yo'], 3: ['cat', 'dog'], 4: ['bird']}
  ```
- 24\. Given scores = {"Ann": 88, "Bob": 95}, print the name of the top scorer.

  ```python
  scores = {"Ann": 88, "Bob": 95}
  print(max(scores, key=scores.get))    # Output: Bob
  ```

### Chapter 16: comprehensions

- 25\. Make a list of the squares of the odd numbers from 1 to 10.

  ```python
  print([x ** 2 for x in range(1, 11) if x % 2 == 1])   # Output: [1, 9, 25, 49, 81]
  ```
- 26\. Build a dictionary that maps each word in \["apple", "fig"\] to its length, and flatten \[\[1, 2\], \[3\], \[4, 5\]\].

  ```python
  print({w: len(w) for w in ["apple", "fig"]})            # Output: {'apple': 5, 'fig': 3}
  print([x for row in [[1, 2], [3], [4, 5]] for x in row])  # Output: [1, 2, 3, 4, 5]
  ```

### Chapters 17 to 21: functions, errors, files, classes

- 27\. Write is\_prime(n) and test it on 1, 2, 15 and 17.

  ```python
  def is_prime(n):
      if n < 2:
          return False
      return all(n % d for d in range(2, int(n ** 0.5) + 1))
  
  print([is_prime(x) for x in (1, 2, 15, 17)])   # Output: [False, True, False, True]
  ```
- 28\. Write average(\*numbers) that returns 0 when called with no arguments.

  ```python
  def average(*numbers):
      return sum(numbers) / len(numbers) if numbers else 0
  
  print(average(2, 4, 9))   # Output: 5.0
  print(average())          # Output: 0
  ```
- 29\. Write fibonacci(n) that returns the first n Fibonacci numbers.

  ```python
  def fibonacci(n):
      sequence = []
      a, b = 0, 1
      for _ in range(n):
          sequence.append(a)
          a, b = b, a + b
      return sequence
  
  print(fibonacci(10))   # Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
  ```
- 30\. Write read\_int(text) that returns the number, or None if the text is not a whole number.

  ```python
  def read_int(text):
      try:
          return int(text)
      except ValueError:
          return None
  
  print(read_int("12"))   # Output: 12
  print(read_int("x"))    # Output: None
  ```
- 31\. Write three lines to a file, then count the lines by reading it back.

  ```python
  with open("lines.txt", "w") as f:
      f.write("a\nb\nc\n")
  
  with open("lines.txt") as f:
      print(sum(1 for _ in f))    # Output: 3
  ```
- 32\. Create a BankAccount class with deposit and withdraw. Withdrawing more than the balance must raise an error.

  ```python
  class BankAccount:
      def __init__(self, owner, balance=0):
          self.owner = owner
          self.balance = balance
  
      def deposit(self, amount):
          self.balance += amount
  
      def withdraw(self, amount):
          if amount > self.balance:
              raise ValueError("insufficient funds")
          self.balance -= amount
  
  acct = BankAccount("Ann", 100)
  acct.deposit(50)
  acct.withdraw(30)
  print(acct.balance)                 # Output: 120
  try:
      acct.withdraw(500)
  except ValueError as e:
      print("Error:", e)              # Output: Error: insufficient funds
  ```

### Challenge

Combine everything: write a program that asks for a sentence, counts how often each word appears (ignoring capitals and punctuation like `,` and `.`), saves the counts to a JSON file, and prints the three most common words. You will use `input()`, `str` methods, a loop or `Counter`, a `try`/`except` around the file work, `with open`, and `json.dump`.

## 24. Cheat Sheet and What to Learn Next

A one-stop summary for quick review. Everything here is explained in the chapter named beside it.

### Syntax patterns at a glance

```python
# Variables and output (Ch 3, 2, 7)
name = "Sam"; age = 30
print(f"{name} is {age}", sep="", end="\n")

# Input (Ch 8)
number = int(input("Number: "))

# Decisions (Ch 9)
if number > 0:
    print("positive")
elif number == 0:
    print("zero")
else:
    print("negative")

# Loops (Ch 10)
for i in range(3):          # 0, 1, 2
    print(i)
while number > 0:
    number -= 1             # must change something, or it never ends

# Functions (Ch 17)
def add(a, b=0, *args, **kwargs):
    """Return a plus b."""
    return a + b

# Errors (Ch 19)
try:
    value = int("x")
except ValueError as err:
    print(err)
else:
    print("ok")
finally:
    print("always")

# Files (Ch 20)
with open("f.txt", "w", encoding="utf-8") as f:
    f.write("hi\n")

# Classes (Ch 21)
class Dog:
    def __init__(self, name):
        self.name = name
    def bark(self):
        return f"{self.name}: Woof"
```

### The four collections (Ch 11 to 15)

|  | List | Tuple | Set | Dict |
| --- | --- | --- | --- | --- |
| Create | `[1, 2]` | `(1, 2)` | `{1, 2}` | `{"a": 1}` |
| Change it | yes | no | yes | yes |
| Duplicates | yes | yes | no | unique keys |
| Get an item | `x[0]` | `x[0]` | `in` only | `x["a"]` |
| Add | `append`, `insert`, `extend` | not possible | `add`, `update` | `d[k] = v`, `update` |
| Remove | `remove`, `pop`, `del`, `clear` | not possible | `remove`, `discard`, `pop` | `pop`, `del`, `clear` |

### Slicing: `x[start:stop:step]` (Ch 7, 11, 12)

| Slice | Meaning |
| --- | --- |
| `x[2:5]` | positions 2, 3, 4 |
| `x[:3]` | first three |
| `x[3:]` | from position 3 to the end |
| `x[-2:]` | last two |
| `x[::2]` | every second item |
| `x[::-1]` | reversed |

### Operators (Ch 5)

| Group | Operators |
| --- | --- |
| Arithmetic | `+  -  *  /  //  %  **` |
| Compare | `==  !=  <  >  <=  >=` |
| Logic | `and  or  not` |
| Identity and membership | `is  is not  in  not in` |
| Assignment | `=  +=  -=  *=  /=  //=  %=  **=  :=` |

### Type conversion and checks (Ch 4, 6)

| Need | Write |
| --- | --- |
| text to number | `int("5")`, `float("2.5")` |
| number to text | `str(5)` |
| list from anything iterable | `list(x)` |
| remove duplicates | `set(x)` |
| the type of a value | `type(x)`, `isinstance(x, int)` |
| is it empty or zero? | `if not x:` |
| is it None? | `if x is None:` |

### Most-used string methods (Ch 7)

`upper` `lower` `strip` `split` `join` `replace` `find` `count` `startswith` `endswith` `title` `isdigit` `zfill`

### Most-used built-in functions (Ch 17)

`print` `input` `len` `range` `type` `int` `float` `str` `list` `dict` `set` `tuple` `sum` `min` `max` `sorted` `reversed` `enumerate` `zip` `abs` `round` `any` `all` `open` `isinstance`

### f-string formats (Ch 7)

| Write | Gives |
| --- | --- |
| `f"{x:.2f}"` | 2 decimals |
| `f"{x:,}"` | thousands commas |
| `f"{x:>8}"` / `<8` / `^8` | right, left, center in 8 spaces |
| `f"{x:05d}"` | zero-padded number |
| `f"{x:.1%}"` | percentage |
| `f"{x=}"` | `x=5` (debugging) |

### Habits that prevent most bugs

- Use names that describe the value, and never reuse built-in names like `list`.
- Test small pieces as you write them.
- Prefer `for item in items` over counting indexes.
- Copy lists and dictionaries on purpose (`.copy()`), because `b = a` shares.
- Handle only the errors you expect.
- Re-run your notebook from the top before trusting it.

### Where to go next

There is no single correct order, but this path builds on these notes. Spend a week or two on each step, and build something small at every step.

1. **Practice with tiny projects.** A number-guessing game, a to-do list saved to a file, a quiz, a word counter, a unit converter, a simple contact book (dictionaries plus a JSON file).
2. **Learn the tools.** A code editor such as VS Code, virtual environments (Chapter 18), and Git for saving versions of your work.
3. **Go deeper on the language.** Generators, decorators, context managers (the idea behind `with`), type hints, regular expressions (`re`), and testing with `pytest`.
4. **Pick a direction.**
   - Data and analysis: `numpy`, `pandas`, `matplotlib`
   - Web and automation: `requests`, `beautifulsoup4`, `flask` or `django`, and scripting repetitive jobs
   - Databases: the built-in `sqlite3` module, then SQL
   - AI and machine learning: `scikit-learn`, then deep-learning libraries
5. **Read other people's code and contribute.** Open-source projects on GitHub welcome small fixes.

The official [Python Tutorial](https://docs.python.org/3/tutorial/index.html) is free and kept up to date for every release. It is written for people who already know a little programming, so it fits well after these notes. When you meet a name you do not know, `help(name)` or a search for `python <name>` usually answers it.

## Sources and Method

Pages opened and read for this guide:

- [Download Python, python.org](https://www.python.org/downloads/): latest release (3.15.2, October 25, 2026), the 3.15.0 release date (October 9, 2026) and which versions are in bug-fix or security-only support. Checked December 8, 2026.
- [The Python Tutorial, docs.python.org](https://docs.python.org/3/tutorial/index.html): the official beginner tutorial, which documents Python 3.15.2.
- [5. Data Structures](https://docs.python.org/3/tutorial/datastructures.html): list methods, tuples, sets, dictionaries, comprehensions, `zip` and `enumerate`.
- [4. More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html): loops, `range`, `break`, `continue` and loop `else`, `match`, default arguments, `*args` and `**kwargs`, `lambda` and docstrings.
- [8. Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html): `try`, `except`, `else`, `finally` and `raise`, and the advice to catch specific errors.

**Your notebooks.** All six uploaded notebooks (basics01 to basics06, saved from Python 3.13.7) were read in full: their text, code and saved outputs. The chapter map in "How to Use These Notes" and the corrections table at the end of Chapter 22 come from that reading.

**Testing.** Every code example in this guide was run in Python 3.13.18, and the outputs shown are what Python printed. The `defaultdict` error from basics06 was reproduced by assigning `list = [1, 2, 3, -2, -6, -4, 5]` before calling `defaultdict(list)`. Error message wording can differ slightly in other Python versions. Examples that use `random` or the current date and time are described rather than shown with fixed output, because they change on every run.

**Facts from memory.** Explanations of general Python behavior that are stable across versions (how slicing works, what mutable means, and similar) come from standard Python knowledge and were checked by running the examples, not looked up page by page.
