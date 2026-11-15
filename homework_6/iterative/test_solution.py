from random import Random

from homework_6.iterative.solution import merge_sort, quick_sort


def check_sorts(nums, expected):
    original = nums[:]

    for sort in (merge_sort, quick_sort):
        result = sort(nums)
        assert result == expected, sort.__name__
        assert result is not nums
        assert nums == original


def test_small_inputs():
    check_sorts([], [])
    check_sorts([7], [7])
    check_sorts([2, 1], [1, 2])
    check_sorts([4, 1, 2], [1, 2, 4])


def test_ordered_and_equal_inputs():
    check_sorts([-2, 0, 3, 5], [-2, 0, 3, 5])
    check_sorts([5, 3, 0, -2], [-2, 0, 3, 5])
    check_sorts([-7] * 1500, [-7] * 1500)


def test_visualization():
    check_sorts(
        [3, -4, 8, 0, -9, 3, 8, -4, 5, 2, -5, 6, 1],
        [-9, -5, -4, -4, 0, 1, 2, 3, 3, 5, 6, 8, 8],
    )


def test_incomplete_last_block():
    nums = [8, -1, 3, 8, -2, 0, 4, -5, 2, 1, -8, 0, -12]
    check_sorts(nums, [-12, -8, -5, -2, -1, 0, 0, 1, 2, 3, 4, 8, 8])


def test_large_mixed_input():
    generator = Random(6)
    nums = [generator.randrange(-100, 101) for _ in range(4097)]
    check_sorts(nums, sorted(nums))


def run_tests():
    tests = [
        test_small_inputs,
        test_ordered_and_equal_inputs,
        test_visualization,
        test_incomplete_last_block,
        test_large_mixed_input,
    ]
    for test in tests:
        test()
    print(f"Iterative: пройдено {len(tests)} тестов")


if __name__ == "__main__":
    run_tests()
