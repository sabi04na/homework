""" Абстракция- это принцип который позволяет скрывать сложные детали реализации.Предостовляя пользователю только необъ
 ходимый функционал.Она позволяет сосредаточиться на том что объект делает а не на том как он это делает
 Абстрактный класс для того чтобы создавать шаблоны для других классов.Они не для того чтобы из них объекты делать"""

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def test(self):
        pass
#

class Dog(Animal):
    def make_sound(self):
        print('gaw gaw') #реализация абстрактного метода

    def test(self):
        print('gaw')

puppy = Dog()
puppy.make_sound()
puppy.test()

print('-------------------------------------------')

"""Переменные класса - общие для всех экземпляров класса
Переменные экземпляра - уникальные для каждого объекта
self-это сам объект    cls-это сам класс
обычные методы можно сказать методы экземпляра
    "def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number
        self.password = User.default_password
        User.user_count += 1"
@ если какой то метод обмечен вот этим то это значит что этот метод относится к классу а не к объектам
"""

class User:
    # переменные класса и они доступны для всех
    user_count = 0
    default_password = "12345678"

    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number
        self.password = User.default_password
        User.user_count += 1

    def get_name(self):
        return self.name
# вот тут метод использовался для доступа к переменной самого объекта

    @classmethod
    def get_user_count(cls):
        return User.user_count
# а вот этот для доступа к переменной класса

    @classmethod
    def create_user(cls, name, phone_number):
        if User.validate_phone_number(phone_number):
            #создаем объект класса User
            new_user = User(name=name, phone_number=phone_number)
            #or
            #new_user = csl(name=name, phone_number=phone_number)
            return new_user
        else:
            raise ValueError(f"неправильный формат телефона{phone_number} ")

#это значит он относится ни к объекту ни к классу.Он просто обычная функция,это функция которую можно взять и вывести из класса кароче она независема
    @staticmethod
    def validate_phone_number(phone_number):
        if not phone_number.isdigit():
             return False
        return True

user_1 = User("Игорь", "996555000001") #1
user_2 = User("Курманбек", "996555000002") #2
print(user_1.name)
print(user_2.name)
print(user_1.password, user_2.password)
print("кол-во пользователей",User.user_count)
User.user_count += 1 #3
user_3 = User("sabo", "996555000003") #4
print("кол-во пользователей",User.user_count)
# как получилось что кол пользователей 4  если я создал 3 объекта ответ вот так ^
print(User.get_user_count())
user_4 = User.create_user(name="ara", phone_number="99655sht000004")