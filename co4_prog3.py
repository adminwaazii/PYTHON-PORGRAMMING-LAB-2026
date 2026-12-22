class Rectangle:
    def __init__(self,length,width):
        self._length=length
        self._width=width

    def __lt__(self,r):
        return (self._length*self._width)<(r._length*r._width)

r1=Rectangle(5,4)
r2=Rectangle(6,5)
if r1<r2:
    print("Rectangle 1 has smaller area")
else:
    print("Rectangle 1 does not have smaller area")
