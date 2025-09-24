# def main():
#     a = 5
#     b = 10
#     c = a + b
#     print(c)

# main()

# f = 10
# h = 39
# g = f + h
# print(g)


# def func():
#     print('asdfgh dcfg')
#     print(45 + 45)

# func()


# print('hello')



#   import random

# def game():
#     papytka = 0
#     secret_number = random.randint(1, 101)

#     while True:
#      user = int(input(f"ВЫВАПРОж:  "))
#      papytka += 1
#      if user == secret_number

#         if game < secret:
#             print("Моё число больше ")
#         elif game > secret:
#             print("Моё число меньше ")
#         else:
#             print("Поздравляю! Ты угадал ")
#             break
 
# game()


# import random

# def play():
#     puzzle = "PYTHON"
#     revealed = ["_"] * len(puzzle)
#     money = 0
#     wheel = [100, 200, 300, "BANKRUPT"]

#     while "_" in revealed:
#         print("Пазл:", " ".join(revealed), "  Акча:",)
#         action = input("(s)pin же (g)uess: ")

#         if action == "g":
#             if input("Пазл жазыңыз: ").upper() == puzzle:
#                 print("Туура! Сиз уттуңуз!"); break
#             else:
#                 print("Туура эмес."); continue

#         if action == "s":
#             result = random.choice(wheel)
#             print("Колесо:", result)
#             if result == "BANKRUPT":
#                 money = 0; continue
#             letter = input("Бир тамга айт: ").upper()
#             if letter in puzzle:
#                 for i, ch in enumerate(puzzle):
#                     if ch == letter:
#                         revealed[i] = letter
#                 money += result
#             else:
#                 print("Мындай тамга жок.")

#     print("Пазл ачылды:", "  Акча:",)

# play()



# def main(a, b, c):
    
#     print(a + b + c)

# main(34, 45 ,67)





# def calc_discount(price, discount):
#     if discount > 50:
#         print("Скидка слишком большая!")
#         return price  
#     new_price = price - (price * discount / 100)
#     return new_price


# print(calc_discount(1000, 10))   
# print(calc_discount(2000, 50))   
# print(calc_discount(1500, 70))  



