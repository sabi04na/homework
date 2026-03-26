class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, new_name):
        self.__name = new_name

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        self.__name = new_age

    def make_sound(self):
        print("ЗВУК")

class Dog(Animal):
    def __init__(self, name, age):
        super().__init__(name, age)

    def make_sound(self):
        print("гав-гав")

class Cat(Animal):
    def __init__(self, name, age):
        super().__init__(name, age)

    def make_sound(self):
        print("мяу-мяу")

dog = Dog("布丁", 3)
cat = Cat("多多", 1)
dog.make_sound()
cat.make_sound()

print(f'Dog: {dog.get_name()}, {dog.get_age()} года')
print(f'Cat: {cat.get_name()}, {cat.get_age()} год')

# Susuzova Sabina