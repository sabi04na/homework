class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.__occupation = occupation
        self.__higher_education = higher_education

    @property
    def occupation(self):
        return self.__occupation

    @occupation.setter
    def occupation(self, value):
        self.__occupation = value

    @property
    def higher_education(self):
        return self.__higher_education

    @higher_education.setter
    def higher_education(self, value):
        self.__higher_education = value

    def introduce(self):
        edu_t = "Есть" if self.higher_education else "Нет"
        print(f"Меня зовут: {self.name}, Я родился {self.birth_date}, По професии {self.occupation},Высшее образование {edu_t}")

class Classmate(Person):
    def __init__(self,name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        edu = "есть" if self.higher_education else "нет"
        print(f"Привет,меня зовут {self.name}, я из группы{self.group_name}, я родился {self.birth_date}, работаю {self.occupation}, высшего образования {edu}")

class Friend(Person):
        def __init__(self,name, birth_date, occupation, higher_education, hobby):
            super().__init__(name, birth_date, occupation, higher_education)
            self.hobby = hobby

        def introduce(self):
            edu = "есть" if self.higher_education else "нет"
            print(f"Привет,меня зовут {self.name}, моё хобби {self.hobby}, я родился {self.birth_date}, работаю {self.occupation}, высшего образования {edu}")


c1 = Classmate('Anna', '2001', 'teacher', False, 'group PI-61')
c2 = Classmate('Alex', '1998', 'doctor', True, 'group BI-62')

f1 = Friend('Aliya', '2004', 'designer', True, 'рисовать')
f2 = Friend('Samat', '1995', 'IT', False, 'баскетбол')

c1.introduce()
c2.introduce()
print("---")
f1.introduce()
f2.introduce()
print("---")
c2.occupation = "mechanic"
print(f"Новая профессия Alex: {c2.occupation}")


