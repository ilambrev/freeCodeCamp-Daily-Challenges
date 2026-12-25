def generate_num_pattern(arr):
    index, value = next([i, arr[i]] for i in range(len(arr)) if isinstance(arr[i], int))
    pattern = []

    if index == 0:
        pattern = list(range(value, value + len(arr), 1))
    elif index == len(arr) - 1:
        pattern = list(range(value + 1 - len(arr), value + 1, 1))
    else:
        pattern = list(range(value - index, value - index + len(arr), 1))

    return pattern


def fiz_buzz(num_pattern):
    fiz_buzz = []

    for num in num_pattern:
        if num % 5 == 0 and num % 3 == 0:
            fiz_buzz.append("FizzBuzz")
        elif num % 5 == 0:
            fiz_buzz.append("Buzz")
        elif num % 3 == 0:
            fiz_buzz.append("Fizz")
        else:
            fiz_buzz.append(num)

    return fiz_buzz


def is_fizz_buzz(arr):
    num_pattern = generate_num_pattern(arr)
    fiz_buzz_proper_pattern = fiz_buzz(num_pattern)

    return arr == fiz_buzz_proper_pattern


# print(is_fizz_buzz([1, 2, "Fizz", 4, "Buzz"]))
# print(is_fizz_buzz([13, 14, "FizzBuzz", 16, 17]))
# print(is_fizz_buzz([1, 2, "Fizz", 4, 5]))
# print(is_fizz_buzz(["FizzBuzz", 16, 17, "Fizz", 19, "Buzz"]))
# print(is_fizz_buzz([1, 2, "Fizz", "Buzz", 5]))
# print(is_fizz_buzz([97, 98, "Buzz", "Fizz", 101, "Fizz", 103]))
# print(is_fizz_buzz(["Fizz", "Buzz", 101, "Fizz", 103, 104, "FizzBuzz"]))
