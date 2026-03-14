"""Тема:основы ООП-объектно ориентированые програмирование
у объекта есть 2 вещи, свойства,действия
class-это шаблон для создания объектов,описывае свойства которые будут иметь объекты и дейсвия которые будут выполняться
__init__ - инициализация
функция внутри класса это методы

GIT-система контроля версий
отслеживает в проекте изменения
Базы данных-SQL,сохранение данных"""

class Car:
    # инициализатор(конструктор)
    def __init__(self,color,model):
        self.color = color
        self.model = model

    def drive_to(self,distination):
        print(f"Car{self.model} driving to {distination}:")

car1 = Car(color='bleak',model='Ford mustang')
car2 = Car(color='silver',model='Subaru Forester')
print("Car 1: ", car1.color, car1.model)
print("Car 2: ", car2.color, car2.model)
car1.drive_to("Bishkek")
car1.color = "red" #можно в ручную
print("Car 1: ", car1.color, car1.model)
car1.change_color("white") #можно через свойства
print("Car 1: ", car1.color, car1.model)


car1.max_speed = 240
print("Car 1: ", car1.max_speed, car1.model)

