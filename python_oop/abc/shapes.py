#!/usr/bin/env python3

from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):
    """Define the methods every shape must implement."""

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Circle(Shape):
    """Represent a circle with a radius."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

    def perimeter(self):
        return 2 * pi * self.radius


class Rectangle(Shape):
    """Represent a rectangle with a width and height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


def shape_info(shape):
    """Print measurements using the object's methods."""
    print("Area: {}".format(shape.area()))
    print("Perimeter: {}".format(shape.perimeter()))


if __name__ == "__main__":
    circle = Circle(5)
    rectangle = Rectangle(4, 6)
    shape_info(circle)
    shape_info(rectangle)
