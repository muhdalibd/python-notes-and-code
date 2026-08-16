"""
Core Concepts of Python Lists
Definition: A data structure used to store multiple items within a single variable.
Flexibility: Unlike rigid arrays in some languages, Python lists can dynamically change in size.
Mixed Data Types: A single list can simultaneously hold integers, strings, floats, and booleans.
Ordered Collection: Items maintain a defined order, meaning each item has a specific index starting at 0.
Mutable: You can freely change, add, and remove items after the list is created.
Allow Duplicates: They can contain duplicate values
"""

name = "abhinav"
# print(name)

names = ["aman", "ravi", "rahul", "yash"]
# print(names)
# print(type(names))
names[2] = "florida"
# print(names)
# print(names[0])
# print(names[-1])
# print(len(names))

list1 = [5, "hello", 34.23, True, 214]
# print(list1)

list1 = [4, 2, 1, 7, 8, 4, 7]
list1.append(9)
list1.append(2)
list1.append([1, 2, 3])
# print(list1)
# print(list1[9])
# print(list1[9][1])

list1.extend([1, 2, 3])
# print(list1)

list1 = [32, 6, 2, 42, 35, 12]
list1.insert(3, 100)
# print(list1)
list1.remove(2)
# print(list1)
list1.pop()
list1.pop(1)
# print(list1)

list1.clear()
# print(list1)


list1 = [32, 6, 2, 42, 35, 12]
# print(min(list1))
# print(max(list1))

list1 = [4,1,2,4,5,3,2,1,3,2,4,5,3,2,1,2]
# print(list1.count(1))
# print(list1.count(4))
# print(list1.count(5))

list1.sort()  # O(nlogn)
# print(list1)
list1.reverse()  # O(n)
# print(list1)

list1 = [1,5,3,2,5,7,3,5]
# print(list1.index(2))
# print(list1.index(5))
# print(list1.index(5, 2))
# print(list1.index(5, 5))


list1 = [1, 2, 3]
list2 = list1   # you give a new name --> Deep Copy
list2.append(4)
# print(list1, id(list1))
# print(list2, id(list2))


list1 = [1, 2, 3]
list2 = list1.copy()   # Shallow Copy
list2.append(4)
# print(list1, id(list1))
# print(list2, id(list2))

# Sub-array = continuous part of an array
# Sub-sequence = non-continuous part of an array (ordering follows)
# Slicing --> range(1, 10)

list1 = [3,4,456,24,312,234,456,42,23]
# print(list1[2:6])   # range(2,6)
# print(list1[2:8:3])   # range(2,8,3)
# print(list1[8:1:-1])   # range(2,8,3)
# print(list1[:5])
# print(list1[6:])
# print(list1[:])
# print(list1[::-1])  # reverse


course_list = ["python", "r", "sql"]
for index, course in enumerate(course_list):
    print(course + " index is " + str(index))