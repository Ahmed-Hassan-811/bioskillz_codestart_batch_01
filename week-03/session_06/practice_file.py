
# print()
# dict()
# set()
# help(print)

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 50:
        return "pass"
    return "F"

print(get_grade(97))

help(get_grade)