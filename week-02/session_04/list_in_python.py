# data type --> data kis trah k ha
# data structure --> kis form ma store hoa ha 
# 1. Strings --> Immutable
# 2. Lists --> Mutable
# 3. Tuple --> Immutable
# 4. Dictionary --> Mutable


# name = (1,2,3,4,5) 
# nm = [1,2,3,4,5]

# print(type(name))
# print(type(nm))

# Lists
# Ordered collection of any type of elements
# Lists are mutable
# Once we create it, we are able to change them

# Syntax

# print(type(name))
# n = list("1,3,4,5,6")
# print(type(n))

# indexing / slicing

# print(name[4:7])


## Mutable
# Change by indexing
# list_01 = [1,3,4,5,6, "Ali", "45"]

# list_01[5] = "abdullah"
# print(list_01)

# last ma addition

# list_01.append(50)
# print(list_01)

# any specific postion
# list_01 = [1,3,4,5,6, "Ali", "45"]
# list_01.extend([87,89])
# print(list_01)

# insert
# list_01 = [1,3,4,5,6, "Ali", "45"]
# list_01.insert(5, "Abdullah")
# print(list_01)


# loops in a list

# marks = [24,56,78,98]
# for m in marks:
#     print(m)


# name = ["Momina", "Rabbia", "Sania", "habiba", "Abdullah"]
# # for i in range(len(name)): # (0, 5)
# #     print(i, name[i] )
# # print(len(name))

# # important functions

# print(len(name)) # length of list
# print("yasir" in ["Momina", "Rabbia", "Sania", "Habiba", "Abdullah"])
# print(54 in [34, 54,65])
# print()


# delete

marks = [12, 45, 65, 67]

# marks.clear() # delete whole elements in a list
# print(marks)

# 2. remove

# marks.remove(65)
# print(marks)

# 3. del

# del marks[0]
# print(marks)

# 4. pop

# marks_01 = marks.pop()
# print(marks_01)

# print(marks.index(65))
# print(marks.count(65))
# print(max(marks))
# print(min(marks))

# if 12 in marks:
#     print(marks.index(12))

# average in list

# average = sum(marks) / len(marks)
# print(average)

# sorting

# marks.sort(reverse=True)
# print(marks)