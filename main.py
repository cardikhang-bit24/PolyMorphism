from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return 3.14*pow(self.radius,2)
class Square(Shape):
    def __init__(self,side):
        self.side = side
    def area(self):
        return pow(self.side,2)
shapes = [Circle(5), Square(7)]
for khang in shapes:
    print(f"{khang.area()} cm^2")