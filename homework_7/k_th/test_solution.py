from itertools import product
from random import Random

from homework_7.k_th.solution import find_kth_largest, find_kth_largest_heapq


def check_kth(nums, k, expected):
    original = nums[:]
    for function in (find_kth_largest, find_kth_largest_heapq):
        assert function(nums, k) == expected
        assert nums == original


def test_examples():
    check_kth([3, 2, 1, 5, 6, 4], 2, 5)
    check_kth([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4)


def test_boundaries_and_duplicates():
    check_kth([7], 1, 7)
    check_kth([-5, -1, -9, -1, 0], 1, 0)
    check_kth([-5, -1, -9, -1, 0], 5, -9)
    check_kth([-5, -1, -9, -1, 0], 3, -1)
    check_kth([4] * 100, 75, 4)
    check_kth(list(range(100)), 27, 73)
    check_kth(list(range(99, -1, -1)), 27, 73)


def test_invalid_k():
    for function in (find_kth_largest, find_kth_largest_heapq):
        for nums, k in (([], 1), ([1], 0), ([1], 2), ([1], -1),
                        ([1, 2], 1.5), ([1], True), ([1], "1")):
            try:
                function(nums, k)
            except (ValueError, TypeError):
                pass
            else:
                raise AssertionError(f"Не отклонено k={k!r}")


def test_exhaustive_small_arrays():
    for size in range(1, 7):
        for values in product((-1, 0, 1), repeat=size):
            nums = list(values)
            expected = sorted(nums, reverse=True)
            for k in range(1, size + 1):
                check_kth(nums, k, expected[k - 1])


def test_random_and_large():
    random = Random(7)
    for size in (7, 64, 1001, 10000):
        nums = [random.randrange(-100, 101) for _ in range(size)]
        expected = sorted(nums, reverse=True)
        for k in (1, 2, size // 2, size):
            check_kth(nums, k, expected[k - 1])


def test_visualization():
    nums = [4, -6, 4, 1, -6, 9, 0, 9, -2, 7, 7, 3, 4]
    roots = [-6, -6, 0, 1, 1, 4, 4, 4, 4]
    for end, expected in zip(range(5, len(nums) + 1), roots, strict=True):
        check_kth(nums[:end], 5, expected)


def run_tests():
    tests = [test_examples, test_boundaries_and_duplicates, test_invalid_k,
             test_exhaustive_small_arrays, test_random_and_large,
             test_visualization]
    for test in tests:
        test()
    print(f"K-th minheap: пройдено {len(tests)} тестов")
    return len(tests)


if __name__ == "__main__":
    run_tests()
