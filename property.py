class circle:
    def __init__(self, radius):
        self._radius=radius
        
    @property
    def radius(self):
        return self._radius
    
    @property
    def area(self):
        return 3.14 * self._radius ** 2
    
my_circle=circle(5)
print("Radius:",my_circle._radius)
print("Area:",my_circle.area)