class Distanse:
    def __init__(self,value,unit):
        self.value = value
        self.unit = unit

    def __str__(self):
        return f"{self.value} {self.unit}"

    def to_meters(self,value,unit):
        if unit == "m":
            return value
        elif unit == "cm":
            return  value / 100
        elif unit == "km":
            return value * 1000
        else:
            return value

    def from_m(self,meters,unit):
        if unit == "m":
            return meters
        elif unit == "cm":
            return meters * 100
        elif unit == "km":
            return meters / 1000
        else:
            return meters

    def __add__(self,other):
        meters1 = self.to_meters(self.value,self.unit)
        meters2 = self.to_meters(other.value,other.unit)

        total_meters = meters1 + meters2

        new_value = self.from_m(total_meters,self.unit)
        return Distanse(new_value,self.unit)


if __name__ == "__main__":
    d1 = Distanse(10,"m")
    d2 = Distanse(2,"km")
    d3 = Distanse(150,"cm")

    print(f"d1 = {d1}")
    print(f"d2 = {d2}")
    print(f"d3 = {d3}")
    print()

    result1 = d1 + d2
    print(f"{d1} + {d2} = {result1}")
    print('---')

    result2 = d2 + d3
    print(f"{d1} + {d3} = {result2}")
    print('---')

    result3 = d3 + d1
    print(f"{d1} + {d3} = {result3}")
