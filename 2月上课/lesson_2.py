"""наследование
можно в дочернем классе переопределять,можно из него вызывать родительский класс
supper указатель на роительский класс, если наш класс не от чего не наследуется в нём supper не надо писать

 Полеморфизм-это способность объектов разных классов реагировать на один и тот же вызов по разному
Важен один маленький нюанс что метод drive_to в обоих классах принимает одинаковое количество параметров
Желатольно чтобы методы дочерних классов принимали такие же параметры как и в родительских, одинаковое сигнатура функций

GIT-система контроля версий отслеживает в проекте изменения.
Репозиторий-'проект' в понимании GIT.Есть еще удаленный репозиторий
коммит-сохранение изменений (как cheekpoint)
git init-создает репозиторий,говорит гиту отслеживай изменения в папке
git add . - отслеживает все изменения or git add сам добавляешь файл который хочешь чтобы гит отслеживал
git commit -m "можно писать коменты типо создал классы и т д" - сохранить и отслеживает изменения
git push"""


# родительский, суперкласс, parent class
class Car:
    def __init__(self, color, model):
        self.color = color
        self.model = model

    def drive_to(self, destination):
        print(f"Машина {self.model} едет в {destination}")

    def change_color(self, new_color):
        self.color = new_color

# дочерний класс, подкласс, child class
class Bus(Car):
    def __init__(self, color, model,seat_number):
        super().__init__(color,model)
        self.seat_number = seat_number
    # def drive_to(self, destination):
    #     super().drive_to(destination)
    #     print(f"Автобус {self.model} едет в {destination}")


class Truck(Car):
    def  __init__(self,model,color,max_weight):
        super().__init__(color,model)
        self.max_weght = max_weight
        self.seat_number = 0

car_mustang = Car(color='black',model='kia')
bus_40 = Bus(color='green', model='Mercedes Benz',seat_number=40)
print(bus_40.color, bus_40.model)
bus_40.drive_to("Bishkek")

print("Type of bus",type(bus_40))
print("Type of bus",type(car_mustang))

#проверяет является ли 'bus_40' объект экземпляром класса 'Bus'
print(isinstance(bus_40,Bus))
print(isinstance(bus_40,Car))

# полиморфизм
vehicles = [bus_40,car_mustang]
for v in vehicles:
    v.drive_to("kant")

