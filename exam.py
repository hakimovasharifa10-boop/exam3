#Вопрос 1 – Классы и объекты

#RU: Объясните, что такое класс и объект в Python. Приведите пример.
#EN: Explain what a class and an object are in Python. Give an example.
#TJ: Шарҳ диҳед, ки класс ва объект дар Python чистанд. Мисол биёред.

#Answer
#Дар питон класс ва объект мухимтарин мафхумхо ба хисоб мераванд.
#Класс- ин накша яъне чертеж мебошад.
#Объект-ин  экземпляри класс мебошад,Агар дар мисол фахмонем класс ин накшаи мошин мебошад 
#ва дар объект мо метавонем аз руи накшаи ин мошин якчанд намуди мошинхоро созем



### Вопрос 2 – Атрибуты и методы

#RU: Чем отличаются атрибуты класса и атрибуты экземпляра? Что такое методы и для чего они нужны?
#EN: What is the difference between class attributes and instance attributes? What are methods and why are they used?
#TJ: Атрибутҳои класс ва атрибутҳои объект чӣ фарқ доранд? Методҳо чистанд ва барои чӣ истифода мешаванд?

#Answer
# Атрибут ин свойстахое мебошанд ки объект дорои он мебошад ба монанди шакл ранг ном ва гайрахо
# Атрибутхо ба 2 кисм чудо мешаванд class atribute ,instance atribute
# Атрибутхои класс ба тамоми объектхои класс таалук дорад
# Атрибутхои объект танхо ба худи объект таалук дорад
# Метод ин яъне функция мебошад  яъне тамоми амалхое ки объект ичро мекунвд масалан move,speak and other
# Методхо 3 намуд мешавандЖ
# instance method,static method,class method



### Вопрос 3 – Инкапсуляция

#RU: Что такое инкапсуляция в Python и как реализовать защищённые или приватные атрибуты?
#EN: What is encapsulation in Python and how to implement protected or private attributes?
#TJ: Инкапсуляция дар Python чист ва чӣ гуна атрибутҳои махфӣ ё ҳифзшударо эҷод кардан мумкин аст?

#Answer
# Инкапсуляция яке аз принципхои ооп мебошад ва он барои махфи нигох доштани маводхои зарури истифода мешавад
# ва мо таввасути метод setter метавонем ба он дастраси пайдо кунем
# 3 наиуди атрибут доранд
# public(password)
# protected( _password )
# privated( __password )

### Вопрос 4 – Наследование

#RU: Что такое наследование? Приведите пример, как создать дочерний класс от родительского.
#EN: What is inheritance? Give an example of creating a child class from a parent class.
#TJ: Наследгирӣ чист? Мисол биёред, ки чӣ гуна синфи фарзанд аз синфи падар эҷод мешавад.


#Answer
# Наследование ин хам яке аз принципхои ооп мебошад ва он метавонад як класс аз класси дигар наследовать кунад
# ва класси дигар атрибут ва методхои класси пешинаро кабул кунад ва инчунин метавонад худ боз атрибут ва методхои нав илова кунад
    



### Вопрос 5 – Полиморфизм

#RU: Объясните, что такое полиморфизм и приведите пример метода, который переопределяется в дочерних классах.
#EN: Explain what polymorphism is and give an example of a method overridden in child classes.

#Answer
#TJ: Полиморфизм чист ва мисоли методеро диҳед, ки дар синфҳои фарзандӣ бознавсозӣ мешавад.
# Полиморфизм ин яке аз принципхои ооп мебошад ва дар он объектхо метавонанд як методро
# бо номи якхела вале бо амалхои гуногун истифода баранд
#Масалан:
    # from abc import ABC,abstractmethod
# class Electric(ABC):
#     @abstractmethod
#     def move(self):--example
#         pass
# class Car(Electric):
#     def move(self):-example
#         print('The car is driving')
# class Bike(Electric):
#     def move(self):-example
#         print('The bike is moving')
        
# trans = [Car(),Bike()]

# for t in trans:
#     t.move()
    




#Tasks

## Задача 1 – BankAccount / Счёт в банке / Ҳисоби бонкӣ

#RU: Создайте класс BankAccount с атрибутами owner (строка) и balance (по умолчанию 0).
#Методы: deposit(amount) – пополнение, withdraw(amount) – снятие (если хватает средств, иначе "Недостаточно средств"), __str__() – вывод баланса.
#Задача: Создать счёт "Alice" с балансом 1000, внести 500, снять 2000 и вывести итоговый баланс.
#*Объяснение:* Проверяет создание класса, методы и контроль баланса.

# class BankAccount:
#     def __init__(self,owner,balance):
#           self.owner = owner
#           self.__balance = balance

#     @property
#     def balance(self):
#         return self.__balance
    
#     def deposit(self,amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"You added {amount} som")
#         else:
#             print("Error!")
    
#     def withdraw(self,amount):
#         if amount <=0:
#             print("Error!")
#         elif amount >self.__balance:
#             print("Not enough money")
#         else:
#             self.__balance -=amount
#             print(f"You take out {amount} som")    

# my_acc = BankAccount("Alice",1000)
# print(f"Current balance {my_acc.balance} som")
# my_acc.deposit(500)
# my_acc.withdraw(2000)

# print(f"Total balance:{my_acc.balance}som")

# # #2
# # ## Задача 2 – Student / Студент / Синф Student
# # #RU: Класс Student с атрибутами name и score.
# # #Метод is_passed() возвращает True, если балл >= 60.
# # #*Объяснение:* Проверка методов, условий и логики возврата True/False.
# # # class Student:
# # #     def __init__(self,name,score):
# # #         self.name = name
# # #         self.score = score
        
# # #     def is_passed(self):
# # #         if self.score>=60:
# # #             return True
# # #         else:
# # #             return False
# # student=Student("Jack",70)
# # print(student.is_passed())

# #3## Задача 3 – User / Пользователь / Истифодабаранда

# #RU: Атрибуты: login, защищённый __password.
# #Методы: check_password(p) → True/False, change_password(old, new).
# #*Объяснение:* Проверка инкапсуляции и методов для проверки и изменения пароля.
# class User:
#     def __init__(self,login,password):
#         self.login=login
#         self.__password=password
#     def check_password(self,p):
#         self.p=p
#         if self.__password == self.p:
#             return True
#         else:
#             return False
        
#     def change_password(self,new,old):
#         self.new=new
#         if self.old==self.password:
#             return True
#         else:
#             return False
    
# user=User("user1","abcd1234")
# print(user.check_password("12345678"))
    

## Задача 4 – Product / Товар / Маҳсулот

#RU: Атрибуты: name, price, quantity.
#Метод total_price() → общая стоимость.
#*Объяснение:* Проверка расчёта на основе атрибутов.
# class Product:
#     def __init__(self,name,price,quantity):
#         self.name = name
#         self.price = price
#         self.quantity=quantity
        
#     def total_price(self):
#         return self.price*self.quantity
    
# product = Product("Jack",50,10)
# print(product.total_price())
        
## Задача 5 – Rectangle / Прямоугольник / Мукаммал

#RU: Атрибуты: length, width.
#Методы: area() – площадь, perimeter() – периметр.
#*Объяснение:* Проверка методов вычисления площади и периметра.
# class Rectangle:
    
#     def __init__(self,length,height):
#         self.length = length
#         self.height = height
        
#     def area(self):
#         return self.height * self.length
    
#     def perimeter(self):
#         return 2*(self.length + self.height)
    
        
# ob1 = Rectangle(int(input('enter length')),int(input('enter height')))

# print(ob1.area())
# print(ob1.perimeter())


## Задача 6 – Car / Машина / Машина

#RU: Атрибуты: brand, year.
#Метод info() → вывод данных.
#*Объяснение:* Проверка атрибутов и метода для вывода информации.
# class Car:
#     def __init__(self,brand,year):
#         self.brand=brand
#         self.year = year
        
#     def info(self):
#         print(f"{self.brand} made in {self.year} years")
        
# car = Car("Toyota",2000)
# car.info()

## Задача 7 – Car & Bike / Машина и Велосипед / Машина ва Велосипед

#RU: Классы: Car, Bike.
#Метод move() → вывод того, как они двигаются.
#*Объяснение:* Проверка полиморфизма и переопределения методов.

# from abc import ABC,abstractmethod
# class Electric(ABC):
#     @abstractmethod
#     def move(self):
#         pass
# class Car(Electric):
#     def move(self):
#         print('The car is driving')
# class Bike(Electric):
#     def move(self):
#         print('The bike is moving')
        
# trans = [Car(),Bike()]

# for t in trans:
#     t.move()


## Задача 8 – Shape / Фигура / Шакл

#RU: Класс Shape. Дочерние: Rectangle, Circle.
#Метод area().
#*Объяснение:* Проверка наследования и вычисления площади для разных фигур.
# class Shape:
#     def area(self):
#         pass 
# class Rectangle(Shape):
#     def __init__(self,width,height):
#         super().__init__()
#         self.width = width
#         self.height = height
#     def area(self):
#         return self.width * self.height
    
# class Circle(Shape):
#     def __init__(self,radius):
#         super().__init__()
#         self.radius = radius
#     def area(self):
#         return 3.14 * self.radius ** 2
    

    
# a1 = Rectangle(5,6)
# a2 = Circle(10)
# print(a1.area())
# print(a2.area())


## Задача 9 – Transport / Транспорт / Нақлиёт

#RU: Класс Transport. Дочерние: Plane, Train.
#Метод speed().
#*Объяснение:* Проверка наследования и реализации методов в дочерних классах.
# from abc import ABC,abstractmethod
# class Transport(ABC):
#     @abstractmethod
#     def speed(self):
#         pass
# class Plane(Transport):
#     def speed(self):
#         print('The plane is driving fast')
# class Train:
#     def speed(self):
#         print('The train is moving faster')
        
# trans = [Plane(),Train()]

# for t in trans:
#     t.speed()

#10
## Задача 10 – Book / Книга / Китоб

#RU: Атрибуты: title, author.
#Создать объект и вывести данные.
#*Объяснение:* Проверка создания объекта и доступа к атрибутам.

# class Book:
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#         print (f"This book with {self.title} belonged to {self.author}")
        
# book = Book("English Stories","William Shakespeare")
# print(book)



