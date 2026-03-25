"""инкапсулыция - это закрытие. _fined- такие атрибуты называются защищенными они могут использоваться внутри класса а вне класса не желательно.__fined-такие атрибты приватные они могут использоватьс внутри класса а за приделами нельзя
Инкапсуляция - это механизм, который объединяет данные (атрибуты) и методы, работающие с этими данными, в единый объект и скрывает детали реализации от пользователя.
B Python инкапсуляция достигается с помощью соглашения об именовании. Атрибуты, которые не предназначены для прямого доступа извне, именуются с одним или двумя подчеркиваниями в начале.
 _одно_подчеркивание : атрибут считается защищенным (protected) и не должен изменяться вне класса.
__два__подчеркивания : атрибут считается приватным (private), и его имя искажается, чтобы избежать случайного переопределения в дочерних классах.
"""

class Car:
    # инициализатор(конструктор)
    def __init__(self, color, model):
        self.color = color
        self.model = model
        self.__fined = False
        self.__max_speed = 100

    def _test(self):
        print(f"Test car color:{self.color}, {self.__fined}")

    def __test2(self):
        print(f"Test private method {self.__max_speed}")

    def drive_to(self, destination):
        if not self.__fined:
            print(f"Машина {self.model} едет в {destination}, max speed {self.__max_speed}")
        else:
            print("Машина оштрафована")
        self.__test2()

    def change_color(self, new_color):
        self.color = new_color


    def fine(self):
        self.__fined = True

    def pay_fine(self):
        self.__fined = False

    #getter - гетер. через него получаем приватный атрибут
    def get_max_speed(self):
        return self.__max_speed

    # setter - сетер. это значит установить,выптавить значение
    def set_max_speed(self, new_max_speed):
        self.__max_speed = new_max_speed

    def set_finder(self,value):
        self.__fined = value

    # getter. @-декоратор
    @property
    def max_speed(self):
        return self.__max_speed

    # setter. @-декоратор
    @max_speed.setter
    def max_speed(self,value):
        print(f"в сеттере{value}")
        if value <= 0:
            #вызываем ошибку
            raise ValueError(f"wrong value {value} for max_speed")
        self.__max_speed = value

car_mustang = Car(color='black', model='Ford Mustang')
car_mustang._test()
print(car_mustang.color)
car_mustang.drive_to('Karakol')
print(car_mustang._Car__max_speed) # нельзя оставлять такой код, это просто для проверок
# print(car_mustang.__max_speed) # ошибка - доступ к приватному атрибуту
# car_mustang.__test2()

car_mustang.__max_speed = 50 # так делать неправильно, может привести к ошибкам
car_mustang.drive_to('Karakol') #не использовать приватные и защищёные и методы снаружи класса

# здание:
car_mustang.fine()    #сделать метод чтобы штрафовать машину
car_mustang.drive_to('Karakol')  #не едетб т.к оштрафовали
print("----")

car_mustang.pay_fine()    #чтобы снимать штраф
car_mustang.drive_to('Karakol')

print("--- max speed ---")
car_mustang.set_max_speed(101)
print(car_mustang.get_max_speed())

print(car_mustang.max_speed)
car_mustang.max_speed = -100    #сторка 56
print(car_mustang.get_max_speed) #не сработал не выставилось

#нужно выбрать 1 из 2 не надо писать 2 варианта, либо через @ либо get_max_

#практическое задание 1
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def gem_name(self):
        return self.name

    def set_name(self, new_name):
        ...


