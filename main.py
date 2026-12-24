from calculations import (
    calculate_average,
    count_positive,
    find_max,
)

numbers = [10, 20, 30]
average = calculate_average(numbers)
assert average == 20
print("Среднее арифметическое:", average)

numbers = [-10, -5, -20]
maximum = find_max(numbers)
assert maximum == -5
print("Максимальное число:", maximum)

numbers = [-1, 0, 1]
positive_count = count_positive(numbers)
assert positive_count == 1
print("Количество положительных чисел:", positive_count)
