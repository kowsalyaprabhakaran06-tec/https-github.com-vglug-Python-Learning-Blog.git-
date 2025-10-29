class Car:
    def __init__(self, name):
        self.car_name = name

    def show(self):
        print(f"My car name is {self.car_name}")

obj1 = Car('Tata')
obj1.show()