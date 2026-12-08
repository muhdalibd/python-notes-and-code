#   1. Divisible by 7 and Multiples of 5

# list = []
# for i in range(1, 101):
#     if(i % 7 == 0 and i % 5 == 0):
#         # list.append(str(i))
#         list.append(i)
# # print(' '.join(list))
# print(list)



#   2. Temperature Converter

# temperature = input("Enter temperature (30C or 98F): ")
# degree = int(temperature[:-1])
# scale = temperature[-1]

# if scale == 'C':
#     fahrenheit = (degree/5)*9 + 32
#     print(fahrenheit)
# elif scale == 'F':
#     centigrade = ((degree-32)/9)*5
#     print(centigrade)
# else:
#     print("Invalid Input")



#   3. Number Guessing Game

# import random
# target = random.randint(1, 10)
# guess = int(input("Enter a number: "))

# while guess != target:
#     guess = int(input("Enter a number: "))
# print("Well gaussed!")



#   4. Construct Pattern (Diamond Pattern)

# num = int(input("Enter a number: "))

# for i in range(num):
#     for j in range(i+1):
#         print("*", end="")
#     print()

# for i in range(num-1):
#     for j in range(num-i):
#         print("*", end="")
#     print()


#   5. Reverse a Word

# str = input("Enter a word: ")

# #   Printing Last to First
# for ch in range(len(str)-1,-1,-1):
#     print(str[ch], end="")
# print()

# # String are Immutabe in Python
# charList = list(str)
# i = 0; j = len(str)-1
# while i < j:
#     t = charList[i]
#     charList[i] = charList[j]
#     charList[j] = t
#     i = i+1
#     j = j-1
# # print(charList)
# print(''.join(charList))

# # print(str[::-1])    # Pythonic Way



#   6. Count Even and Odd Numbers

# numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# # even , odd = 0, 0
# even = odd = 0
# for x in numbers:
#     if x % 2 == 0:
#         even = even + 1
#     else:
#         odd = odd + 1
# print(even, odd)


#   7. Print Items with Types