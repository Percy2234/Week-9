import math


class Shape:
    def __init__(self, name) -> None:
        self.name = name
    
    def getPerimeter(self):
        return 0.0
    
    def getArea(self):
        return 0.0
    
    
class Rectangle(Shape) :
    def __init__(self, width,height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height
    def getPerimeter(self):
        return 2*(self.width + self.height)
    
    def getArea(self):
        return self.width * self.height
    def __str__(self):
        return f"Rectangle width : {self.width}, height : {self.height}"

class Hexagon(Shape) :
    def __init__(self,side):
        super().__init__("Hexagon")
        self.side = side
    def getPerimeter(self):
        return 6* self.side
    
    def getArea(self):
        return (3 * math.sqrt(3) / 2) * (self.side *self.side)
    
    def __str__(self):
        return f"Hexagon: side : {self.side}"
    
rect = Rectangle(4, 5)
hexagon = Hexagon(3)


print(rect)
print("Perimeter:", rect.getPerimeter())
print("Area:", rect.getArea())

print(hexagon)
print("Perimeter:", hexagon.getPerimeter())
print("Area:", hexagon.getArea())
