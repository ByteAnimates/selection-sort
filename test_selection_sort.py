"""
Run it: python3 test_selection_sort.py   (or: pytest)
"""

from selection_sort import selection_sort
from main import VALUES, bubble_swaps, counts, sort_with_passes


def test_it_sorts_in_place():
    a = list(VALUES)
    assert selection_sort(a) == sorted(VALUES)
    assert a == sorted(VALUES)


def test_exactly_n_minus_one_swaps_whatever_the_input():
    # The swap on the last line is unconditional: when the smallest remaining value is
    # already in place, the array swaps a slot with itself. So the count is a property
    # of the length and of nothing else.
    for data in ([], [1], sorted(VALUES), sorted(VALUES, reverse=True), VALUES, [7] * 6):
        assert counts(data)[1] == max(0, len(data) - 1), data


def test_it_never_speeds_up():
    expected = len(VALUES) * (len(VALUES) - 1) // 2
    got = {counts(d)[0] for d in (sorted(VALUES), sorted(VALUES, reverse=True), VALUES)}
    assert got == {expected}


def test_fewest_swaps_is_a_worst_case_claim_not_a_universal_one():
    # This is the one the caption overstates. Selection sort wins on the worst input and
    # LOSES on the best one, where bubble sort does no swaps at all.
    rev = sorted(VALUES, reverse=True)
    assert counts(rev)[1] < bubble_swaps(rev)
    assert counts(sorted(VALUES))[1] > bubble_swaps(sorted(VALUES)) == 0


def test_a_placed_value_never_moves_again():
    frames = sort_with_passes(VALUES)
    for i, row in enumerate(frames[1:], 1):
        assert row[:i] == frames[-1][:i]


def test_edge_cases():
    assert selection_sort([]) == []
    assert selection_sort([1]) == [1]
    assert selection_sort([3, 3, 3]) == [3, 3, 3]
    assert selection_sort([2, 1]) == [1, 2]


if __name__ == '__main__':
    passed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith('test_'):
            fn()
            print(f'  ok  {name}')
            passed += 1
    print(f'\n{passed} tests passed\n')
