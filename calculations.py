def calculate_average(numbers):
    if len(numbers) == 0:
        raise ValueError("Нельзя вычислить среднее пустого списка")

    total = 0
    for number in numbers:
        total = total + number
    return total / len(numbers)


def find_max(numbers):
    maximum = numbers[0]
    for number in numbers:
        maximum = max(maximum, number)
    return maximum


def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count = count + 1
    return count


def analyze_numbers(numbers):
    if len(numbers) == 0:
        raise ValueError("Нельзя анализировать пустой список")

    total = 0
    maximum = numbers[0]
    minimum = numbers[0]

    for number in numbers:
        total += number
        maximum = max(maximum, number)
        minimum = min(minimum, number)

    average = total / len(numbers)

    return minimum, maximum, average
