from itertools import product
from random import Random

from homework_7.heapsort.solution import heapsort, sift_down_max


def check_sort(nums):
    arr = nums[:]
    assert heapsort(arr) is arr
    assert arr == sorted(nums)


def test_small_inputs():
    for nums in ([], [7], [2, 1], [1, 2], [3, 1, 2], [4, 1, 3, 2]):
        check_sort(nums)


def test_order_duplicates_negative():
    for nums in ([7] * 100, [-5, 0, -5, 3, 2, -9],
                 list(range(100)), list(range(100, 0, -1))):
        check_sort(nums)


def test_exhaustive_small_arrays():
    for size in range(7):
        for values in product((-1, 0, 1), repeat=size):
            check_sort(list(values))


def test_random_and_large():
    random = Random(7)
    for size in (8, 9, 15, 16, 17, 1001, 10000):
        check_sort([random.randrange(-100, 101) for _ in range(size)])


def test_visualization():
    nums = [12, -3, 7, 12, -8, 0, 5, -3, 9, -10, 2]
    arr = nums[:]
    for index in range(len(arr) // 2 - 1, -1, -1):
        sift_down_max(arr, index, len(arr))
    assert arr == [12, 12, 7, 9, 2, 0, 5, -3, -3, -10, -8]
    states = [
        [12, 9, 7, -3, 2, 0, 5, -8, -3, -10],
        [9, 2, 7, -3, -10, 0, 5, -8, -3],
        [7, 2, 5, -3, -10, 0, -3, -8],
        [5, 2, 0, -3, -10, -8, -3],
        [2, -3, 0, -3, -10, -8],
        [0, -3, -8, -3, -10],
        [-3, -3, -8, -10],
        [-3, -10, -8],
        [-8, -10],
        [-10],
    ]
    expected = [-10, -8, -3, -3, 0, 2, 5, 7, 9, 12, 12]
    for end, active in zip(range(10, 0, -1), states, strict=True):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down_max(arr, 0, end)
        assert arr[:end] == active
        assert arr[end:] == expected[end:]
    assert heapsort(nums[:]) == expected


def run_tests():
    tests = [test_small_inputs, test_order_duplicates_negative,
             test_exhaustive_small_arrays, test_random_and_large,
             test_visualization]
    for test in tests:
        test()
    print(f"Heapsort: пройдено {len(tests)} тестов")
    return len(tests)


if __name__ == "__main__":
    run_tests()
