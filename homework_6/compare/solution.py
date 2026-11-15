"""
Задача 1. Compare

Объяснение решения
------------------
Merge sort делит список пополам, пока в каждой части не останется
по одному числу. На обратном пути merge сливает две отсортированные
части в общий буфер. Каждый раз берем меньшее из двух первых
оставшихся чисел. Если они равны, берем число из левой части.
Готовый отрезок переносим из буфера обратно в список.

Quick sort берет число из середины отрезка за опорное. partition
собирает меньшие числа слева, равные посередине, большие справа.
Зона равных уже на месте. Вызываем сортировку для левой и правой
частей. Отрезки длины 0 и 1 сразу возвращаем.

Обе функции работают с копией и возвращают отсортированный список.
Merge sort сохраняет порядок, последовательно выбирая минимум из
двух отсортированных частей. В quick sort все числа в левой части
меньше любого числа в средней и правой. После сортировки боковых
частей весь отрезок идет по возрастанию.

Визуализация работы алгоритма
-----------------------------
Берем [3, -4, 8, 0, -9, 3, 8, -4, 5]. Длина нечетная, а повторы
попадут в разные половины merge sort и в одну зону quick sort.

Merge sort сначала делит список на [3, -4, 8, 0] и [-9, 3, 8, -4, 5].
Ниже порядок слияний после деления до одиночных элементов.
Правая граница отрезка не включается.

Отрезок | Две части                   | После слияния
[0, 2)  | [3] + [-4]                  | [-4, 3]
[2, 4)  | [8] + [0]                   | [0, 8]
[0, 4)  | [-4, 3] + [0, 8]            | [-4, 0, 3, 8]
[4, 6)  | [-9] + [3]                  | [-9, 3]
[7, 9)  | [-4] + [5]                  | [-4, 5]
[6, 9)  | [8] + [-4, 5]               | [-4, 5, 8]
[4, 9)  | [-9, 3] + [-4, 5, 8]        | [-9, -4, 3, 5, 8]
[0, 9)  | [-4, 0, 3, 8] + [-9, -4, 3, 5, 8]
        |                            | [-9, -4, -4, 0, 3, 3, 5, 8, 8]

На последнем слиянии сначала берем -9 справа. Затем первые
оставшиеся числа равны -4, поэтому сначала берем -4 слева.

Quick sort на том же списке
Отрезок | Опорное | Меньше               | Равны    | Больше
[0, 9)  | -9      | []                   | [-9]     | [8, 0, -4, 3, 8, -4, 5, 3]
[1, 9)  | 8       | [0, -4, 3, -4, 5, 3] | [8, 8]   | []
[1, 7)  | -4      | []                   | [-4, -4] | [3, 5, 3, 0]
[3, 7)  | 3       | [0]                  | [3, 3]   | [5]

На первом шаге в середине стоит минимум -9. Число 3 с позиции 0
меняется местами с 5 в конце. После обмена снова проверяем позицию 0,
потому что 5 еще не отнесли к нужной группе. Слева от -9 выходит
пусто, поэтому первый непустой вызов идет вправо. Там опорным
становится максимум 8, и следующий непустой вызов идет влево.
Обе восьмерки остаются на месте. После разбиения по 3 с обеих
сторон остается по одному числу, и рекурсия заканчивается.

Оценка сложности
----------------
Merge sort работает за O(n log n). На каждом из O(log n) уровней
слияния в сумме обрабатывают n чисел. Буфер и копия занимают O(n),
в стеке вызовов одновременно O(log n) кадров.

Quick sort в среднем на случайном порядке работает за O(n log n),
в худшем случае за O(n²). Одно разбиение линейное по длине отрезка.
Если опорное каждый раз крайнее по величине и все числа разные,
длина уменьшается всего на один. Стек в среднем занимает O(log n),
в худшем случае O(n). Вместе с копией это O(n) памяти. На длинной
цепочке неудачных разбиений можно достичь предела рекурсии Python.

Замеры
------
timed использует perf_counter и возвращает результат функции и время
в секундах. Декоратором оборачиваем только внешний вызов сортировки.
Обе функции получают одинаковые данные, подготовленные до замера.
Копирование списка входит во время обеих сортировок.

Запуск из корня репозитория: python -m homework_6.compare.solution
На каждом входе берем медиану пяти замеров по 4000 чисел.

Вход                   | Merge sort, мс | Quick sort, мс
Перемешанные числа     |           6.32 |           5.32
Два значения           |           5.80 |           0.35
Все числа равны        |           7.55 |           0.27

На перемешанных разных числах quick sort делит отрезки много раз.
На одинаковых числах хватает одного разбиения, потому что весь
список попадает в зону равных. Когда чередуются два значения,
хватает двух разбиений. Merge sort проходит все уровни слияния
на каждом из этих входов.
"""

from functools import wraps
from random import Random
from statistics import median
from time import perf_counter


def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        started = perf_counter()
        result = function(*args, **kwargs)
        return result, perf_counter() - started

    return wrapper


def merge(values, buffer, left, middle, right):
    first = left
    second = middle

    for index in range(left, right):
        if first < middle and (second == right or values[first] <= values[second]):
            buffer[index] = values[first]
            first += 1
        else:
            buffer[index] = values[second]
            second += 1

    for index in range(left, right):
        values[index] = buffer[index]


def partition(values, left, right, pivot):
    less = left
    index = left
    greater = right

    while index < greater:
        if values[index] < pivot:
            values[less], values[index] = values[index], values[less]
            less += 1
            index += 1
        elif values[index] > pivot:
            greater -= 1
            values[index], values[greater] = values[greater], values[index]
        else:
            index += 1

    return less, greater


def merge_sort(nums):
    values = nums[:]
    buffer = [0] * len(values)

    def sort(left, right):
        if right - left <= 1:
            return

        middle = (left + right) // 2
        sort(left, middle)
        sort(middle, right)
        merge(values, buffer, left, middle, right)

    sort(0, len(values))
    return values


def quick_sort(nums):
    values = nums[:]

    def sort(left, right):
        if right - left <= 1:
            return

        pivot = values[(left + right) // 2]
        less, greater = partition(values, left, right, pivot)
        sort(left, less)
        sort(greater, right)

    sort(0, len(values))
    return values


def benchmark(size=4000, repeats=5):
    random_values = list(range(size))
    Random(6).shuffle(random_values)
    cases = {
        "Перемешанные числа": random_values,
        "Два значения": [index % 2 for index in range(size)],
        "Все числа равны": [7] * size,
    }
    measure_merge = timed(merge_sort)
    measure_quick = timed(quick_sort)
    results = {}

    for name, nums in cases.items():
        merge_times = []
        quick_times = []

        for _ in range(repeats):
            _, merge_seconds = measure_merge(nums)
            _, quick_seconds = measure_quick(nums)
            merge_times.append(merge_seconds)
            quick_times.append(quick_seconds)

        results[name] = median(merge_times), median(quick_times)

    return results


if __name__ == "__main__":
    print(f"{'Вход':<22} {'Merge sort, мс':>14} {'Quick sort, мс':>14}")
    for name, (merge_time, quick_time) in benchmark().items():
        print(f"{name:<22} {merge_time * 1000:14.2f} {quick_time * 1000:14.2f}")
