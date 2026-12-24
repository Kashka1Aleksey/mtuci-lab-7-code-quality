from calculations import (
    calculate_average,
    count_positive,
    find_max,
)

numbers = [10, 20, 30]
average = calculate_average(numbers)
print("Среднее арифметическое:", average)

numbers = [-10, -5, -20]
maximum = find_max(numbers)
print("Максимальное число:", maximum)

numbers = [-1, 0, 1]
positive_count = count_positive(numbers)
print("Количество положительных чисел:", positive_count)
