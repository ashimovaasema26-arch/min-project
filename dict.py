# a = {
#     'name': 'asema',
#     'age' :  17,
#     'phone_number': '0500337705'     #keys - возвращает все ключи словаря
# }
# print(a.keys())


# phone = {
#     'brand': 'apple',
#     'model': 'iphone 17 pro',
#     'color': 'orange Titan',
#     'made in': 'China',
#     'GB': '1T',
#     'price': '1800$'
# }
# print(phone.keys())



# my_dict = {'name': 'Asema', 'age': 17, }
# all_keys = my_dict.keys()


# data = {'x': 10, 'y': 20, 'z': 30}
# all_values = data.values()


# my_dict = {'name': 'Asema', 'age': 17, 'city': 'Kyrgyzstan'}
# all_items = my_dict.items()
# print(my_dict)


# person =  {'name': 'Asema', 'age': 17,}
# age = person.get('age', 0)
# height = person.get('height', 180)

# print(age)


# # 1. Создайте словарь с несколькими парами ключ-значение. Удалите один элемент.
# my_dict = {"a": 1, "b": 2, "c": 3}
# print( my_dict)
# del my_dict["b"]
# print( my_dict)

# # 2. Создайте словарь с несколькими парами ключ-значение. Добавьте новую пару.
# my_dict = {"name": "Asem", "age": 17}
# print( my_dict)
# my_dict["city"] = "Bishkek"
# print( my_dict)

# # 3. Создайте словарь. Выведите первые две пары ключ-значение (срез словаря).
# my_dict = {"x": 10, "y": 20, "z": 30, "w": 40}
# print( my_dict)
# first_two = dict(list(my_dict.items())[:2])
# print( first_two)

# # 4. Создайте два словаря. Объедините их в третий словарь.
# dict1 = {"apple": 3, "banana": 5}
# dict2 = {"orange": 7, "grape": 9}
# update = {**dict1, **dict2}
# print( dict1)
# print( dict2)
# print( update)

# # 5. Создайте словарь. Замените одно значение на новое.
# my_dict = {"car": "BMW", "color": "black"}
# print(my_dict)
# my_dict["color"] = "white"
# print( my_dict)


