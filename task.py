# coins = 100
# spent = 0

# while True:
#     print("Товары: яблоко (20), хлеб (30), молоко (40), стоп")
#     choice = input("Что купить? ")

#     if choice == "стоп":
#         break
#     elif choice == "яблоко":
#         price = 20
#     elif choice == "хлеб":06
#         price = 30
#     elif choice == "молоко":
#         price = 40
#     else:
#         print("Такого товара нет!")
#         continue

#     if coins < price:
#         print("Недостаточно средств!")
#         continue

#     coins -= price
#     spent += price
#     print(f"Куплено: {choice}. Осталось {coins} монет.")

# print(f"Итого: потратил {spent}, осталось {coins}.")




# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):   
#         if n  % i == 0:     
#             return False
#     return True             

# print(is_prime(7))   
# print(is_prime(10))   







# pin = input("Введите PIN: ")

# if pin == "":
#     print("Ошибка: PIN пустой!")
# elif pin == "1234":
#     print("Доступ разрешён!")
#     balance = 1000  

#     while True:
#         print("\nМеню:")
#         print("1. Посмотреть баланс")
#         print("2. Снять деньги")
#         print("3. Пополнить счёт")
#         print("4. Выйти")

#         choice = input("Выберите действие: ")

#         if choice == "1":
#             print("Ваш баланс:", balance, "сом")

#         elif choice == "2":
#             amount = int(input("Сколько хотите снять? "))
#             if amount > balance:
#                 print("Недостаточно средств!")
#             else:
#                 balance -= amount
#                 print("Вы сняли", amount, "сом. Новый баланс:", balance)

#         elif choice == "3":
#             amount = int(input("Сколько хотите пополнить? "))
#             balance += amount
#             print("Вы пополнили счёт на", amount, "сом. Новый баланс:", balance)

#         elif choice == "4":
#             print("Выход из системы...")
#             break

#         else:
#             print("Неверный выбор!")

# else:
#     print("Доступ запрещён!")



