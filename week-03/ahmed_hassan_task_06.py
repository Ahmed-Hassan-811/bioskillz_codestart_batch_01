# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 06: Functions & Libraries (Session 06)
# ============================================================
#
#  Name            : Ahmed Hassan
#  GitHub username : Ahmed-Hassan-811
#  Date            : 13-Dec-2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 06 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_06.py   (no spaces)
#                    e.g. ali_raza_task_06.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download marks.csv from the CodeStart GitHub repo and save
#  it in the SAME folder as this file (needed for Task 4).
#  Install the libraries once, in the VS Code terminal:
#      pip install pandas openpyxl     (Mac: pip3 install ...)
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  def f(x):
#         return x * 2
#     print(f(4))
#     My prediction:
#
      # 8
#
# 2)  def g():
#         print("Hi")
#     r = g()
#     print(r)
#     My prediction:
#
      # Hi
      # None
#
# 3)  def h(a, b=10):
#         return a + b
#     print(h(5))
#     My prediction:
#
      # 15
#
# 4)  print(round(7.456, 1))
#     My prediction:
#
      # 7.5
#
# 5)  import math
#     print(math.sqrt(49))
#     My prediction:
#
      # 7.0
#
# 6)  for i, c in enumerate("ab"):
#         print(i, c)
#     My prediction:
#
      # 0 a
      # 1 b

# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print the average of 72 and 95, then
# print the square root of 16. It has 4 bugs.
#
#     def average(nums)
#         total = sum(nums)
#         avg = total / len(nums)
#
#     result = average(72, 95)
#     print(f"Average: {result}")
#
#     import maths
#     print(maths.sqrt(16))
#
# Hint: one bug gives no error at all. The average prints as
# None. Why?
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

def average(nums):                            # Bug 1: Missing colon ':' after function definition
    total = sum(nums)
    avg = total / len(nums)
    return avg                                # Bug 2: Function didn't return avg, so it returned None

result = average([72, 95])                    # Bug 3: average() takes one list argument, not two separate numbers
print(f"Average: {result}")

import math                                   # Bug 4: Module is named 'math', not 'maths'
print(math.sqrt(16))

# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------
# Write two functions:
#   calc_bmi(weight, height)  -> returns weight / height ** 2
#   bmi_category(bmi)         -> returns "Underweight" (below
#                                18.5), "Normal" (below 25),
#                                "Overweight" (below 30) or
#                                "Obese"
# Then ask for weight (kg) and height (m), call both
# functions, and print the result rounded to 2 decimals.
#
# Example:
#   Weight (kg): 68
#   Height (m): 1.72
#   BMI: 22.99 (Normal)
#
# Bonus: move both functions into health.py and import them.
#
# Write your code below:

def calc_bmi(weight, height):
    return weight / (height ** 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

w = float(input("Weight (kg): "))
h = float(input("Height (m): "))
bmi = calc_bmi(w, h)
print(f"BMI: {bmi:.2f} ({bmi_category(bmi)})")

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------
# Write these three functions. Each one must RETURN its answer
# (not print it) and have a one-line docstring.
#   circle_area(r) -> the area of a circle (use math.pi)
#   is_even(n)     -> True if n is even, otherwise False
#   c_to_f(c)      -> Celsius to Fahrenheit (c * 9 / 5 + 32)
# Then call each one with test values and print the results.
#
# Example:
#   circle_area(3) -> 28.27   (rounded to 2 decimals)
#   is_even(7)     -> False
#   c_to_f(37)     -> 98.6
#
# Write your code below:

import math

def circle_area(r):
    """Return the area of a circle given its radius."""
    return math.pi * (r ** 2)

def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0

def c_to_f(c):
    """Convert Celsius temperature to Fahrenheit."""
    return (c * 9 / 5) + 32

print(round(circle_area(3), 2))
print(is_even(7))
print(c_to_f(37))

# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  def greet(name, greeting="Hello"):
#         return f"{greeting}, {name}!"
#     print(greet("Sara", "Salam"))
#     My prediction:
#
      # Salam, Sara!
#
# 2)  def add(a, b):
#         print(a + b)
#     x = add(2, 3)
#     print(x)
#     My prediction:
#
      # 5
      # None
#
# 3)  def min_max(nums):
#         return min(nums), max(nums)
#     print(min_max([4, 9, 1]))
#     My prediction:
#
      # (1, 9)
#
# 4)  print(divmod(17, 5))
#     My prediction:
#
      # (3, 2)
#
# 5)  print(sorted(["kiwi", "fig", "mango"], key=len))
#     My prediction:
#
      # ['fig', 'kiwi', 'mango']

#
# 6)  from math import ceil
#     print(ceil(4.1))
#     My prediction:
#
      # 5

# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should define a function that returns the
# total of a list, call it, and save the total to total.txt.
# It has 4 bugs.
#
#     def get_total(nums):
#         total = 0
#         for n in nums:
#             total += n
#     return total
#
#     result = get_total([10, 20, 30])
#     print(total)
#
#     with open("total.txt", "r") as f:
#         f.write(result)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
# Hint: write() only accepts strings.

def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total                                    # Bug 1: 'return total' must be indented inside the function

result = get_total([10, 20, 30])
print(result)                                       # Bug 2: 'total' is local to the function; print 'result' instead

with open("total.txt", "w") as f:                   # Bug 3: Opened in read mode "r" instead of write mode "w"
    f.write(str(result))                            # Bug 4: write() requires a string, so convert result with str()

# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------
# marks.csv looks like this:
#     name,marks
#     Ali,72
#     Sara,95
#     Omar,64
#     Hina,88
#
# 1. Write a function get_grade(marks) that returns:
#      A (90+), B (80+), C (70+), D (50+), otherwise F
# 2. Read marks.csv with csv.DictReader.
#    Remember: the marks come in as strings, so use int().
# 3. For each student, build a line like  "Ali: 72 - C"
# 4. Print every line and save them all to report.txt
# 5. Print the class average at the end.
#
# Expected output:
#   Ali: 72 - C
#   Sara: 95 - A
#   Omar: 64 - D
#   Hina: 88 - B
#   Class average: 79.75
#
# Bonus: read the same file with pandas (pd.read_csv) and
# print df["marks"].mean() to check your average.
#
# Write your code below:

import csv
import pandas as pd

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

lines = []
all_marks = []

with open("marks.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["name"]
        m = int(row["marks"])
        all_marks.append(m)
        line = f"{name}: {m} - {get_grade(m)}"
        lines.append(line)
        print(line)

with open("report.txt", "w") as out:
    out.write("\n".join(lines))

class_avg = sum(all_marks) / len(all_marks)
print(f"Class average: {class_avg:.2f}")

# Bonus check with pandas
df_marks = pd.read_csv("marks.csv")
print("Pandas check mean:", df_marks["marks"].mean())

# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Turn a calculation from YOUR field into a function. It must
# take parameters, return a value and have a docstring.
# Choose ONE option (or create your own):
#
#   Option A: GC content
#     gc_content(seq) returns the percentage of G and C in a
#     DNA sequence.
#     Example: gc_content("ATGCGC") -> 66.67
#
#   Option B: Dilution calculator (C1V1 = C2V2)
#     dilution_volume(c1, c2, v2) returns V1, the volume of
#     stock you need.
#     Example: dilution_volume(10, 2, 50) -> 10.0
#
#   Option C: Your own idea
#     Any formula from your subject. Describe it in a comment
#     first, then call your function with at least 2 test
#     values.
#
# Write your code below:

def dilution_volume(c1, c2, v2):
    """Return the stock volume V1 needed using the dilution formula C1 * V1 = C2 * V2."""
    return (c2 * v2) / c1

print(dilution_volume(10, 2, 50))
print(dilution_volume(5, 0.5, 100))
