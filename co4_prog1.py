class Rectangle:
    def __init__(self,l,b):
        self.l=l
        self.b=b

    def area(self):
        return self.l*self.b

    def perimeter(self):
        p=2*(self.l+self.b)
        return p

    def compare(self,obj2):
        if self.area()==obj2.area():
            print("Both rectangles have equal areas")
        else:
            print("Both rectangles have different areas")

l1=int(input("Enter length of rectangle 1: "))
b1=int(input("Enter breadth of rectangle 1: "))
l2=int(input("Enter length of rectangle 2: "))
b2=int(input("Enter breadth of rectangle 2: "))
obj1=Rectangle(l1,b1)
obj2=Rectangle(l2,b2)
print("Area of rectangle 1:",obj1.area())
print("Area of rectangle 2:",obj2.area())
print("Perimeter of rectangle 1 is:",obj1.perimeter())
print("Perimeter of rectangle 2 is:",obj2.perimeter())
obj1.compare(obj2)
