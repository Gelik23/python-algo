from random import Random
from unittest.mock import call, patch

from homework_6.k_th import solution
from homework_6.k_th.solution import find_kth_largest


def test_examples():
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_rank_boundaries():
    assert find_kth_largest([-7], 1) == -7
    assert find_kth_largest([-9, 0, -1, 3, 3], 1) == 3
    assert find_kth_largest([-9, 0, -1, 3, 3], 5) == -9


def test_invalid_rank():
    for nums, k in (([], 1), ([1], 0), ([1], -1), ([1, 2], 3)):
        try:
            find_kth_largest(nums, k)
        except ValueError:
            continue
        raise AssertionError(f"Ожидали ValueError для {nums}, k={k}")


def test_duplicate_ranks():
    assert find_kth_largest([4] * 1000, 501) == 4
    assert find_kth_largest([-2, -8, -2, -5, -2], 3) == -2
    assert find_kth_largest([-2, -8, -2, -5, -2], 4) == -5


def test_visualization():
    original = [8, -4, 8, 0, -9, 3, 8, -4, 5]
    nums = original[:]
    with patch.object(solution, "randrange", side_effect=[3, 2, 1]) as choose:
        assert find_kth_largest(nums, 8) == -4
        assert choose.call_args_list == [call(0, 9), call(0, 3), call(1, 3)]
    assert nums == original


def test_narrowing_to_the_right():
    nums = [-9, 4, -2, 4, 0, 9, -2]
    with patch.object(solution, "randrange", side_effect=[0, 2]) as choose:
        assert find_kth_largest(nums, 2) == 4
        assert choose.call_args_list == [call(0, 7), call(1, 7)]


def test_all_ranks_on_a_mixed_input():
    generator = Random(6)
    nums = [generator.randrange(-20, 21) for _ in range(51)]
    for k, expected in enumerate(sorted(nums, reverse=True), start=1):
        assert find_kth_largest(nums, k) == expected


def run_tests():
    tests = [
        test_examples,
        test_rank_boundaries,
        test_invalid_rank,
        test_duplicate_ranks,
        test_visualization,
        test_narrowing_to_the_right,
        test_all_ranks_on_a_mixed_input,
    ]
    for test in tests:
        test()
    print(f"K-th: пройдено {len(tests)} тестов")


if __name__ == "__main__":
    run_tests()
