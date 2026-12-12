
#print("python"[::-1])
#print("Yes" == "yes")
#print( 5 > 3 and not False)

# loops in python

# repeated set of iteration
# iteration (block of code)
# iterable object

# scenerio 
# A --> 10 bar likho

# print("python") # --> 20 times???????????????
# print("python")
# print("python")
# print("Python")

# for loop --> definite loop --> we give a define repeat (how many times a block of code)
# while loop --> indefinite loop --> we give a condition (jab tak condition falsa ha loop run kra gi)

# loop syntax
# i = "sawera" # use to store information
# print(i)
# for --> keyword ha for loop initiate hoti ha
# n,i,j,letter,ch --> loop variable
# in --> keword
# range(start,stop,step) --> function 
# : syntax
#    indentation
# print()

# for n in range(1,10): # stop khud inlcude nahi hota - print 1000 times
#     print("Momina")

# for i in range(1,19):
#     print(f"Welcome to codestart, {i}")

# f("Welcome ro codestart, {i}") # error spot

# for letter in "python":
#     print(letter)
# print("Loop Done!")

# for i in range(1,5,2):
#     print(i)

# for i in range(5,2):
#     print(i)

# for i in range(10,0,-1):
#     print(i, end=" ")

# n = 0 # first variable
# for i in range(1,5): # for loop
#     n += i # first variable ma loop variable ko add kr rha ho
# print(n)

# ctrl + /
# name = input("write your name:")
# count = 0

# for j in name.lower():
#     if j in "aeiou":
#         count += 1
# print(f"Total vovels in my name: {count}")



# highest = 0
# for i in range(1,5):
#     mcount = 1arks = int(input(f"Marks {i}:"))
#     if marks > highest:
#         highest = marks

# print(f"Highest Marks:{highest}")
# print(highest)


# count = 1 
# while count < 5:
#     print(count, end=" ")
#     count += 1

# for n in range(1,11):
#     if n == 4:
#         pass # break (to disconnect the loop)
#     print(n, end=" ")
# print("Loop ended")


# for i in range(6,1,-1):
#     print("A" * i)



# n = int(input("total No of students:"))
# total, passed, top = 0,0,0

# for i in range(1, n+1):
#     marks = int(input(f"Total marks:{i}:"))
#     total += marks
#     if marks > 50:
#         passed += 1
#     if marks > top:
#         top = marks

# print(f"Passed: {passed}/{n}")
# print(f"Average: {total/n:.1f}")
# print(f"top marks: {top}")

# for i in range(20):
#     print("hi" * i)


# for i in range(2,10,3):
#     print(i, end="")


# for i in range(1,5): # 1,2,3,4
#     for j in range(1,5): # 1,2,3,4
#         print(i * j, end=" ") # 1, 2, 3, 4 # 2, 4, 6, 
#     print()

# 1 table

# for i in range(2,3): # 1,2,3,4
#     for j in range(1,11): # 1,2,3,4
#         print(f"{i} x {j} = {i * j}") # 1, 2, 3, 4 # 2, 4, 6, 
#     print()


