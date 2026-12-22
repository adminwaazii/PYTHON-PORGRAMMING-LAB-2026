import graphics.rectangle
print("Rectangle area:",graphics.rectangle.rect_area(4,5))

import graphics.circle as c
print("Circle area:",c.circle_area(3))
print("Circle perimeter:",c.circle_perimeter(3))

from graphics.rectangle import rect_perimeter
print("Rectangle perimeter:",rect_perimeter(4,5))

from graphics.graphics3d.cuboid import cuboid_area,cuboid_perimeter
print("Cuboid area:",cuboid_area(2,3,4))
print("Cuboid perimeter:",cuboid_perimeter(2,3,4))

from graphics.graphics3d.sphere import *
print("Sphere area:",sphere_area(2))
print("Sphere perimeter:",sphere_perimeter(2))
