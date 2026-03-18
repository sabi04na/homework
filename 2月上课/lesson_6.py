"""множественное наследование."""

class Animal:
    def move(self):
        print("Животное двигается")

class Swimming(Animal):
    def move(self):
        print("плавает")

class Flying(Animal):
    def move(self):
        super().move()
        print("летает")

class Duck(Flying,Swimming):
    ...
    def move(self):
        super().move()
        print("Утка плавает и летает ")

duck = Duck()
duck.move()
duck.move()
#MRO method resolution order
print(Duck.mro())
print(Swimming.mro())