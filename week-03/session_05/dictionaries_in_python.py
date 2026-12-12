
# Dictionaries is mutable --> Only value is mutable not key
marks = {"Usama":  48 , "Maleeha": 49, "habiba": 47}

# 1. we use curly bracket
# 2. key - value pair
# 3. key and value is separated by : --> colon
# 4. each key - value pair is separated by comma ","

# function
# print(marks)
# print(marks.keys())
# print(marks.values())
# print(marks.items())
# print(type(marks))
# print(len(marks))


# mutable or immutable 
marks = {"Usama":  48 , "Maleeha": 49, "habiba": 47}
# marks["Maleeha"] = 46
# marks["Alisbha"] = 43
# print(marks)
# print(len(marks))
# print["Maleeha"] = "Sania"

# key is immutable, string, tuple, number
# value is mutable, any data type

# marks = {"Usama":  48 , "Maleeha": 49, "habiba": 47}
# marks.pop("Maleeha")
# marks.clear()
# dict_2 = marks.copy()
# print(dict_2)

# loops with dictionaries

# marks = {"Usama":  48 , "Maleeha": 49, "habiba": 47}


# for name in marks:
#     print(name)
# for name,n in marks.items():
#     print(name,n, end=" ")


# get 
# marks = {"Usama":  48, "usama": 47 , "Maleeha": 49, "habiba": 47} # keys are case sensitive
# print(marks)
# # print(marks["Yasir"])
# print(marks.get("Yasir", 0))
# print(marks)


# name = {"yasir, usama": 47}
# print(name)
# print(len(name))

# marks = {"Usama":  48, "usama": 47 , "Maleeha": 49, "habiba": 47} 
# # marks.update({"rabbia": 34}) ; print(marks)

# print(sorted(marks.values()))


# methods of dictionaries

# nam = dict.fromkeys(["ali", "sara"], 2)
# print(len(nam))
