from homework_6.compare.solution import benchmark, merge_sort, quick_sort, timed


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
    check_sorts([5, 1, 4, 2], [1, 2, 4, 5])


def test_ordered_and_equal_inputs():
    check_sorts([-2, 0, 3, 5], [-2, 0, 3, 5])
    check_sorts([5, 3, 0, -2], [-2, 0, 3, 5])
    check_sorts([7] * 1500, [7] * 1500)


def test_large_reverse_input():
    check_sorts(list(range(1500, 0, -1)), list(range(1, 1501)))


def test_visualization():
    check_sorts(
        [3, -4, 8, 0, -9, 3, 8, -4, 5],
        [-9, -4, -4, 0, 3, 3, 5, 8, 8],
    )


def test_timed():
    @timed
    def add(first, second):
        return first + second

    result, seconds = add(2, second=3)
    assert result == 5
    assert seconds >= 0
    assert add.__name__ == "add"


def test_benchmark():
    results = benchmark(size=24, repeats=3)
    assert set(results) == {
        "Перемешанные числа",
        "Два значения",
        "Все числа равны",
    }
    for merge_time, quick_time in results.values():
        assert merge_time >= 0
        assert quick_time >= 0


def run_tests():
    tests = [
        test_small_inputs,
        test_ordered_and_equal_inputs,
        test_large_reverse_input,
        test_visualization,
        test_timed,
        test_benchmark,
    ]
    for test in tests:
        test()
    print(f"Compare: пройдено {len(tests)} тестов")


if __name__ == "__main__":
    run_tests()
