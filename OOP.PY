# class BankAccount:
#     def __init__(self):   
#         self.__balance = 0   

#     def deposit(self, amount):
#         self.__balance += amount  

#     def withdraw(self, amount):
#         if amount > self.__balance:
#             print("Insufficient balance")   
#         else:
#             self.__balance -= amount        

#     def get_balance(self):
#         return self.__balance   


# b = BankAccount()
# b.deposit(1000)           
# b.withdraw(500)          
# print(b.get_balance())   



# class Employee:
#     def __init__(self):   
#         self.__salary = 0   

#     def set_salary(self, salary):  
#         self.__salary = salary

#     def get_salary(self):          
#         return self.__salary


# e = Employee()
# e.set_salary(50000)                
# print(e.get_salary())       



# class Employee2:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def show(self):
#         print("Employee2 Name:", self.name, "Salary:", self.salary)


# emp2 = Employee2('Jessa', 10000)
# print("Employee2 Name:", emp2.name, "Salary:", emp2.salary)
# emp2.show()

# print('-' * 30)



# class Employee3:
#     def __init__(self, name, salary):  
#         self.name = name
#         self.__salary = salary


# emp3 = Employee3('Jessa', 10000)
# try:
#     print(emp3.__salary)  
# except AttributeError as e:
#     print("Error accessing private salary:", e)

# print('-' * 30)



# class Employee4:
#     def __init__(self, name, salary):   
#         self.name = name
#         self.__salary = salary

#     def show(self):
#         print("Employee4 Name:", self.name, "Salary:", self.__salary)


# emp4 = Employee4('Jessa', 10000)
# emp4.show()




# class Calculator:
#     def remainder(self, a, b):
#         return a % b

#     def minus(self, a, b):
#         return a - b

#     def times(self, a, b):
#         return a * b

#     def divide(self, a, b):
#         if b == 0:
#             return "На ноль делить нельзя!"
#         return a / b

#     def two_times(self, a):
#         return a * 2
    
#     def times_y_less1(self, a, b):
#         return a * (b - 1)

#     def power2(self, a):
#         return a ** 2


# c = Calculator()
# print("remainder:", c.remainder(20, 6))
# print("minus:", c.minus(20, 10))
# print("times:", c.times(20, 40))
# print("divide:", c.divide(20, 5))
# print("two_times:", c.two_times(7))
# print("times_y_less1:", c.times_y_less1(5, 10))
# print("power2:", c.power2(9))



# class Calculator:
#     def mod(self, x, y):      
#         return x % y

#     def sub(self, x, y):     
#         return x - y

#     def mul(self, x, y):      
#         return x * y

#     def div(self, x, y):      
#         if y == 0:
#             return "Нельзя делить на ноль"
#         return x / y

#     def double(self, x):      
#         return x * 2

#     def mul_y_minus1(self, x, y):
#         return x * (y - 1)

#     def square(self, x):       
#         return x ** 2


# calc = Calculator()

# print("mod:", calc.mod(20, 6))
# print("sub:", calc.sub(20, 10))
# print("mul:", calc.mul(20, 40))
# print("div:", calc.div(20, 5))
# print("double:", calc.double(7))
# print("mul_y_minus1:", calc.mul_y_minus1(5, 10))
# print("square:", calc.square(9))





# class Animal:
#     def speak(self):
#         return "The animal makes a sound"

# class Dog(Animal):
#     def speak(self):
#         return "Woof-woof!"

# class Cat(Animal):
#     def speak(self):
#         return "Meow-meow!"

# def make_sound(animal):
#     print(animal.speak())

# dog = Dog()
# cat = Cat()

# make_sound(dog) 
# make_sound(cat) 




# class Animal:
#     def speak(self):
#         return "..."

# class Cat(Animal):
#     def speak(self):
#         return "Meow!"

# class Cow(Animal):
#     def speak(self):
#         return "Moo!"

# class Dog(Animal):
#     def speak(self):
#         return "Woof!"

# def say(animal):
#     print(animal.speak())

# say(Cat())
# say(Cow())
# say(Dog())





# class Burger:
#     def prepare(self):
#         return "Just a simple burger "


# class CheeseBurger(Burger):
#     def prepare(self):
#         return "Cheeseburger "

# class VeggieBurger(Burger):
#     def prepare(self):
#         return "Veggie burger "

# class BurgerShop:
#     def create_burger(self):
#         return Burger()

#     def order_burger(self):
#         burger = self.create_burger()
#         print("Order received!")
#         print(burger.prepare())
#         print("Enjoy your meal! \n")


# class CheeseBurgerShop(BurgerShop):
#     def create_burger(self):
#         return CheeseBurger()

# class VeggieBurgerShop(BurgerShop):
#     def create_burger(self):
#         return VeggieBurger()

# if __name__ == "__main__":
#     shops = [CheeseBurgerShop(), VeggieBurgerShop()]

#     for shop in shops:
#         shop.order_burger()


