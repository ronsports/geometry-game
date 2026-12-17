import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, lowleft, upright):
        low_x, low_y = (lowleft.x, lowleft.y) if isinstance(lowleft, Point) else lowleft
        up_x, up_y = (upright.x, upright.y) if isinstance(upright, Point) else upright

        return low_x < self.x < up_x and low_y < self.y < up_y

    def distance(self, x, y):
        return math.hypot(self.x - x, self.y - y)

    def distance_from_point(self, point):
        return self.distance(point.x, point.y)


class Rectangle:
    def __init__(self, lowleft_point, upright_point):
        self.lowleft = lowleft_point
        self.upright = upright_point

    def area(self):
        width = self.upright.x - self.lowleft.x
        height = self.upright.y - self.lowleft.y
        return width * height