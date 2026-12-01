class Car:
    def __init__(self, make, model, sticker):
        self.make =make
        self.model =model
        self.sticker =sticker
    def discount_price(self):
        return self.sticker*.90
    def display(self):
        print("Make:", self.make)
        print("Model:", self.model)
        print("Sticker Price: $",self.sticker)
        print("Discount Price: $", self.discount_price())

class Sportcar(Car):
    def __init__(self, make, model, sticker, wheels, engine, interior):
        super().__init__(make, model, sticker)
        self.wheels = wheels
        self.engine = engine
        self.interior= interior
    def sport_wheels(self):
        if self.wheels == "Y":
            return 1000
        else:
            return 0
    def sport_engine(self):
        if self.engine == "Y":
            return 3000
        else:
            return 0
    def sport_interior(self):
        if self.interior == "Y":
            return 2000
        else:
            return 0
    def updated_price(self):
        total = self.discount_price()
        total = total + self.sport_wheels()
        total = total + self.sport_engine()
        total = total + self.sport_interior()
        return total
car1 = Car("Toyota", "Camry", 30000)
car2 = Car("Honda", "Accord", 35000)

sport1 = Sportcar("Ford", "Mustang", 45000, "Y", "Y", "Y")
sport2 = Sportcar("Chevrolet", "Camaro", 40000, "Y", "N", "Y")

print("Car information")
car1.display()
print()

print("Car information")
car2.display()
print()

print("Sportcar information")
sport1.display()
print("Sport Wheels:", sport1.wheels)
print("Sport Engine:", sport1.engine)
print("Sport Interior:", sport1.interior)
print("Updated Price: $", sport1.updated_price())
print()

print("Sportcar information")
sport2.display()
print("Sport Wheels:", sport2.wheels)
print("Sport Engine:", sport2.engine)
print("Sport Interior:", sport2.interior)
print("Updated Price: $", sport2.updated_price())
print()

print("Testing all options")
options = ["Y", "N"]
for wheels in options:
    for engine in options:
        for interior in options:
            testcar = Sportcar("Ford", "Mustang", 45000,
                               wheels, engine, interior)
            print("Wheels:", wheels)
            print("Engine:", engine)
            print("Interior:", interior)
            print("Updated Price: $", testcar.updated_price())
            print("-------------------")
