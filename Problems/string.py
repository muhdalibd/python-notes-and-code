"""
Core Characteristics of Python Strings
Immutable: You cannot modify characters inside an existing string.
Ordered Sequence: Each character has a specific position (index) starting from 0.
Iterable: You can loop through a string character by character.
"""

name = "abhinav"
grade = 'A'
company = "PW Skills"
introduction = """My name is Abhinav
I live in Bangalore
I love Coding
"""

# print(introduction, type(introduction))


name = "Physics Wallah"
# # name[5] = 'X'
# name += " Skills"
# print(name)
# print(name[4])
# print(name[-10])
# print(len(name))

# greed = "Hello"
# print(greed*3)

# String Immutable
# String operations create new String

# print(name.lower())
# print(name.upper())
# print(name.capitalize())

# print(name.replace('W', 'G'))
# print(name.count('s'))

str = "Hello World"
# print(str.replace("Hello", "Hey"))
# print(str)
# print(str.startswith("Hello"))
# print(str.startswith("Hey"))

# print(str.endswith("World"))
# print(str.endswith("Hey"))

# print(str.index('o'))
# print(str.index("lo "))

# print(str[2:8])
# print(list(str))

# user = "         abhinav   awasthi      "
# print(user)
# print(user.strip(" "))

# password = "------PW - Skills-------"
# print(password.strip("-"))


str = "Hello my name is abhinav"
# print(list(str))
# print(str.split(" "))
# print(str.split("a"))

list1 = ['a', 'b', 'h', 'i', 'n', 'a', 'v']
str = "".join(list1)
# print(str)

str = "*".join(list1)
# print(str)

str = "hello".join(list1)
# print(str)

str = "Hello\nAbhinav"
print(str)

str = "Hello\tAbhinav"
print(str)

print(ord('A')) # ASCII 