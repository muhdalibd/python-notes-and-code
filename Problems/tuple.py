"""
📝 Core Properties of a Python Tuple
Here is the correct breakdown of what a tuple actually is:
Immutable: You cannot add, remove, or change elements once created.
Ordered: Elements stay in a fixed, defined sequence.
Heterogeneous: They can store different data types (e.g., strings, integers, floats) together.
Allow Duplicates: The same value can appear multiple times.
Static Size: Because they cannot grow or shrink, they are fixed in memory.
"""
tuple1 = ("hello", 123, 23.232, True, 324.423)
# print(tuple1)
# print(type(tuple1))
# print(len(tuple1))
# print(tuple1[3])
# print(tuple1[-5])

# append(), extend(), insert(), remove(), pop(), 
# clear(), copy(), sort(), reverse() --> not possible

tuple1 = (1, 2, 3)
tuple2 = tuple1
# # tuple2.append(4)
# # tuple2 = tuple1.copy()
# print(tuple1, id(tuple1))
# print(tuple2, id(tuple2))

tuple1 = (3,4,456,24,312,234,456,42,23)
# print(tuple1[2:5])
# print(tuple1.count(456))

list1 = list(tuple1)
print(list1)