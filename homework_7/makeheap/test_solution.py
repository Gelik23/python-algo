from collections import Counter
from itertools import product
from random import Random

from homework_7.makeheap.solution import makeheap, makeheap_n_log_n, sift_down


def check_heap(nums):
    for function in (makeheap_n_log_n, makeheap):
        arr = nums[:]
        assert function(arr) is arr
        assert Counter(arr) == Counter(nums)
        for index in range(1, len(arr)):
            assert arr[(index - 1) // 2] <= arr[index]


def test_small_inputs():
    for nums in ([], [7], [2, 1], [1, 2], [3, 2, 1], [4, 1, 3, 2]):
        check_heap(nums)


def test_order_duplicates_negative():
    for nums in ([7] * 31, [-5, 0, -5, 3, 2, -9],
                 list(range(50)), list(range(50, 0, -1))):
        check_heap(nums)


def test_incomplete_last_level():
    for size in (7, 8, 9, 15, 16, 17, 31, 32, 33):
        check_heap(list(range(size, 0, -1)))


def test_exhaustive_small_arrays():
    for size in range(7):
        for values in product((-1, 0, 1), repeat=size):
            check_heap(list(values))


def test_random_and_large():
    random = Random(7)
    for size in (10, 101, 1000, 10000):
        check_heap([random.randrange(-100, 101) for _ in range(size)])


def test_visualization():
    nums = [12, -3, 7, 12, -8, 0, 5, -3, 9, -10, 2]
    arr = nums[:]
    states = [
        [12, -3, 7, 12, -10, 0, 5, -3, 9, -8, 2],
        [12, -3, 7, -3, -10, 0, 5, 12, 9, -8, 2],
        [12, -3, 0, -3, -10, 7, 5, 12, 9, -8, 2],
        [12, -10, 0, -3, -8, 7, 5, 12, 9, -3, 2],
        [-10, -8, 0, -3, -3, 7, 5, 12, 9, 12, 2],
    ]
    for index, expected in zip(range(4, -1, -1), states, strict=True):
        sift_down(arr, index, len(arr))
        assert arr == expected
    assert makeheap(nums[:]) == states[-1]
    assert makeheap_n_log_n(nums[:]) == states[-1]


def run_tests():
    tests = [test_small_inputs, test_order_duplicates_negative,
             test_incomplete_last_level, test_exhaustive_small_arrays,
             test_random_and_large, test_visualization]
    for test in tests:
        test()
    print(f"Makeheap: пройдено {len(tests)} тестов")
    return len(tests)


if __name__ == "__main__":
    run_tests()
