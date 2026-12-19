import math

class Time:
    """Represents the time of the day."""
    def __init__(self, hour=0, minute=0, second=0) -> None:
        assert Time.is_valid(hour, minute, second), "Invalid time"
        self.hour = hour
        self.minute = minute
        self.second = second
                
    def print_time(self):
        s = f"{self.hour:02d}:{self.minute:02d}:{self.second:02d}"
        print(s)

    def time_to_int(self):
        minutes = self.hour * 60 + self.minute
        seconds = minutes * 60 + self.second
        return seconds

    @staticmethod
    def int_to_time(seconds):
        minutes, seconds = divmod(seconds, 60)
        hours, minutes = divmod(minutes, 60)
        time = make_time(hours, minutes, seconds)
        return time

    def add_time(self, hours, minutes, seconds):
        seconds_to_add = make_time(hours, minutes, seconds).time_to_int()
        total_seconds = self.time_to_int() + seconds_to_add
        return Time.int_to_time(total_seconds)

    def is_after(self, time):
        return self.time_to_int() > time.time_to_int()

    def __str__(self) -> str:
        s = f"{self.hour:02d}:{self.minute:02d}:{self.second:02d}"
        return s

    # Operator overloading
    def __add__(self, other):
        seconds = self.time_to_int() + other.time_to_int()
        return Time.int_to_time(seconds)

    # Check validity
    @staticmethod
    def is_valid(hour, minute, second):
        if hour < 0 or minute < 0 or second < 0:
            return False
        if minute > 60 or second > 60:
            return False
        if not isinstance(hour, int) or not isinstance(minute, int) or not isinstance(second, int):
            return False
        return True


def make_time(hour, minute, second):
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time


lunch = make_time(11, 59, 1)
lunch.print_time()
# print(Time.int_to_time(34800).print_time())


start = Time.int_to_time(34800)
end = start.add_time(1, 32, 0)
end.print_time()
# print(end.is_after(start))
# print(end)

time = Time(9, 40, 0)
# print(time)

time = Time()
# print(time)

duration = Time(1, 33)
end = start + duration
# print(end)

class Date:
    """Represnts the date - year, month and date"""
    def __init__(self, year, month, day) -> None:
        assert Date.is_valid(year, month, day), "Invalid date"
        self.day = day
        self.month = month
        self.year = year

    @staticmethod
    def is_valid(year, month, day):
        if not isinstance(year, int) or not isinstance(month, int) or not isinstance(day, int):
            return False
        if month < 1 or month > 12 or day < 1 or day > 31:
            return False 
        if year < 0:
            return False
        return True

    def __str__(self) -> str:
        return f"{self.year:04d}-{self.month:2d}-{self.day}"

    def is_after(self, date):
        return self.to_tuple() > date.to_tuple()
    
    def to_tuple(self):
        return (self.year, self.month, self.day)


def make_date(year, month, date):
    d = Date()
    assert year > 0, "Invalid year"
    d.year = year
    assert month > 0 and month < 13, "Invalid month"
    d.month = month
    assert date > 0 and date < 32, "Invalid date"
    d.date = date
    return d

def print_date(d):
    print(f"{d.year:04d}-{d.month:02d}-{d.date:02d}")


def is_after(d1, d2):
    dt1  = (d1.year, d1.month, d1.date)
    dt2  = (d2.year, d2.month, d2.date) 
    return dt1 > dt2

d1 = Date(2026, 12, 12)
# print_date(d1)

d2 = Date(2060, 12, 31)
print(d1.is_after(d2))


class Point:
    """Represents the coordinates of a point in a 2-D space."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def translate(self, dx, dy):
        self.x += dx
        self.y += dy

    def translated(self, dx, dy):
        point = copy(self)
        point.translate(dx, dy)
        return point

    def __eq__(self, other) -> bool:
        return self.x == other.x and self.y == other.y


start = Point(3, 4)
start_dup = start
# print(p1) 

p1 = Point(200, 100)
p2 = Point(200, 100)
print("Same points", p1 == p2)

from copy import copy 
end = copy(start)
print("Same objects:", start == start_dup)
end.translate(1, 2)
print(end)
print(start)


class Line:
    def __init__(self, p1: Point, p2: Point):
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f"Line connecting: [{self.p1}, {self.p2}]"

l = Line(start, end)
print(l)


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_radius(self):
        return self.radius

    def set_radius(self, radius):
        self.radius = radius

    def get_area(self):
        return math.pi * self.radius ** 2

    def equal(self, c):
        return self.radius == c.radius

    def bigger(self, c):
        if self.radius > c.radius:
            return self
        return c

    def __str__(self):
        return f"Circle of radius: {self.radius}"

    def __add__(self, other):
        c = Circle(self.radius + other.radius)
        return c

c1 = Circle(10)
c2 = Circle(5)
print(c1 + c2)


class Container:

    def __init__(self):
        self.mylist = []

    def size(self):
        return len(self.mylist)

    def add(self, elem):
        self.mylist.append(elem)


class Queue(Container):
    
    def remove(self):
        if (len(self.mylist) == 0):
            return None
        
        return self.mylist.pop(0)

class Stack(Container):
    def remove(self):
        if (len(self.mylist) == 0):
            return None
        return self.mylist.pop()
 