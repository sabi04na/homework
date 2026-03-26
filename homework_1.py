class Person:
    def __init__(self,name,birth_date,occupation,higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education
    def introduce(self):
        edu_t = "Есть" if self.higher_education else "Нет"
        print(f"Меня зовут: {self.name},Я родился {self.birth_date},По професии {self.occupation},Высшее образование {edu_t}")

person1 = Person('Anna','2001','teacher',False)
person2 = Person('Alex','1998','doctor',True)
person3 = Person('Aliya','2004','IT',False)

people = [
    (1,person1),
    (2,person2),
    (3,person3)
]

for number,person in people:
    print(f"Имя: {person.name}")
    print(f"Дата рождения: {person.birth_date}")
    print(f"Профессия: {person.occupation}")
    print(f"Высшее образование: {person.higher_education}")
    print()

person1.introduce()
person2.introduce()
person3.introduce()

Person('Anna','2001','teacher',False)
# Стоит исправить на:
Person('Anna', '2001', 'teacher', False)