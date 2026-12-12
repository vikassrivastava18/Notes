def print_n_times(string, n):
    if n > 0:
        print(string)
        print_n_times(string, n - 1)

print_n_times("Spam", 5)


def countdown_by_two(count):
    if count == 0:
        print("Blastoff!")
    else:
        print(count)
        countdown_by_two(count - 2)

# countdown_by_two(10)

def get_days():
    from time import time
    now = time()

    sec_per_day = 24 * 60 * 60
    days = int(now / sec_per_day)
    print(days)

get_days()

def get_hour_mins():
    from time import time
    now = time()

    secs_per_day = 24 * 60 * 60
    remaining_secs = now % secs_per_day

    hours_now = int(remaining_secs / 3600)
    secs_remaining = remaining_secs % 3600
    mins_now = int(secs_remaining / 60)
    secs_now = int(secs_remaining % 60)

    print(hours_now, mins_now, secs_now)

# get_hour_mins()


def is_triangle(a, b, c):
    return a < b + c and b < a + c and c < a + b

# print(is_triangle(3, 4, 5))
# print(is_triangle(5, 7, 11))
# print(is_triangle(5, 7, 120))

def recurse(n, s):
    if n == 0:
        print(s)
    else:
        recurse(n-1, n+s)

recurse(3, 0)


def spread_brackets(ls):
    output = []

    for item in ls:
        if (isinstance(item, list)):
            output = output + spread_brackets(item)
        else:
            output.append(item)

    return output

print(spread_brackets([1,2,3,[4,5,[6,7]]]))