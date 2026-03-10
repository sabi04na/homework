class Car:
    # инициализатор(конструктор)
    def __init__(self,color,model):
        self.color = color
        self.model = model

car1 = Car(color='bleak',model='Ford mustang')
car2 = Car(color='silver',model='Subaru Forester')
print("Car 1: ", car1.color, car1.model)
print("Car 2: ", car2.color, car2.model)

