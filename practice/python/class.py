class Time:
    """Represents the time of the day."""

    def __init__(self, hour=0, minute=0, second=0) -> None:
        assert self.is_valid(), "Invalid time"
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
    def is_valid(self):
        if self.hour < 0 or self.minute < 0 or self.second < 0:
            return False
        if self.minute > 60 or self.second > 60:
            return False
        if not isinstance(self.hour, int) or not isinstance(self.minute, int) or not isinstance(self.second, int):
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
print(Time.int_to_time(34800).print_time())


start = Time.int_to_time(34800)
end = start.add_time(1, 32, 0)
end.print_time()
print(end.is_after(start))
print(end)

time = Time(9, 40, 0)
print(time)

time = Time()
print(time)

duration = Time(1, 33)
end = start + duration
print(end)

class Date:
    """Represnts the date - year, month and date"""


def make_date(year, month, date):
    d = Date()
    assert year > 0 and year < 2500, "Invalid year"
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

d1 = make_date(2026, 12, 12)
# print_date(d1)

d2 = make_date(2060, 12, 31)
# print(is_after(d1, d2))
