import math

def is_prime(n: int) -> bool | AssertionError:
    """Return true for a prime number input."""
    if not isinstance(n, int):
        raise AssertionError("Number should be integer")
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

# print("3 is prime: ", is_prime(3))
# print("2 is prime: ", is_prime(2))
# print("57 is prime: ", is_prime(57))
# print("13 is prime: ", is_prime(13))


def sum_digits(s: str) -> int | None:
    total = 0

    for char in s:
        try:
            total += int(char)
        except ValueError:
            print("Invalid input")
            return None
            # raise AssertionError("Invalid input")
    return total

print(sum_digits("12345"))
print(sum_digits("1234e"))

def dot_product(tA: tuple, tB: tuple):
    return sum([tA[i] * tB[i] for i in range(len(tA))])

tA= (1, 2, 3)
tB = (4, 5, 6)
# print(dot_product(tA, tB))


def count_sqrts(num_list: list) -> int:
    count = 0

    for item in num_list:
        if item ** 2 in num_list:
            count += 1

    return count

# print(count_sqrts([3, 4, 2, 1, 9, 25]))

def anagrams(w1, w2):
    return sorted(w1) == sorted(w2)

print(anagrams("aab", "abb"))
print(anagrams("abba", "baba"))

def flatten(ls: list):
    """Recursively flatten a list."""
    result = []

    for item in ls:
        if isinstance(item, list):
            result += flatten(item)
        else:
            result.append(item)

    return result

print(flatten([1,2,3,[4,5,[6]]]))


def check_brackets(s: str):
    """Check if the code bock has brackets in valid syntax"""
    open_brackets = ["{", "[", "("]
    closed_brackets = ["}", "]", ")"]

    tracker = []

    for char in s:
        if char in open_brackets:
            tracker.append(char)
        elif char in closed_brackets:
            last_bracket = tracker.pop()
            if not closed_brackets.index(char) == open_brackets.index(last_bracket):
                return False

    return len(tracker) == 0

print(check_brackets("{[([[]])]}[[[]]]"))
print(check_brackets("{[)]}"))
print(check_brackets("{{[()]}}[({"))