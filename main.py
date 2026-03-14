# names_list = ["  марія ", "олег    ", "софія", "оля   ", "   мирослава", "  юра  ", "  віка" ]
# print(names_list)

# def remove_spaces(names):
#     new_list = list(map(lambda name: name.strip(), names))
#     return new_list

# list_without_spaces = remove_spaces(names_list)
# print(list_without_spaces)    

# def camel_case(names):
#     new_list = list(map(lambda name: name.capitalize(), names))
#     return new_list


# print(camel_case(list_without_spaces))    

# #######2.1

# math_club = {"Аня", "Ігор", "Марія"}
# art_club = {"Марія", "Олег", "Софія"}

# print(math_club.union(art_club))

# #######2.2

# event_A = {"Максим", "Катя", "Оля", "Юра"}
# event_B = {"Оля", "Мирослава", "Юра", "Віка"}
# print(event_A.symmetric_difference(event_B))

# #######2.3

# bought_bread = {"Оля", "Таня", "Ігор", "Степан"}
# bought_milk = {"Ігор", "Оля", "Давид"}
# print(bought_bread.intersection(bought_milk))