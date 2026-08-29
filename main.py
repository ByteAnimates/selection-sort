"""
Run it: python3 main.py

The reel makes two claims about selection sort, and checking them at the bottom of this
file turned one of them up as overstated:

  1. it never speeds up — sorted input costs exactly what reversed input costs. TRUE, and
     the more useful of the two.
  2. "exactly n-1 swaps, the fewest of any simple sort." The first half is exactly right.
     The second half is only true in the WORST case: on an already-sorted array bubble
     sort does zero swaps and selection sort still does n-1, because its swap is
     unconditional. What selection sort actually guarantees is a CEILING — n-1 swaps no
     matter what you feed it, where bubble and insertion sort are O(n squared) swaps on
     bad input. That is the property worth knowing, and it is a stronger claim than the
     one it is usually stated as.
"""

from selection_sort import selection_sort

VALUES = [24, 11, 45, 18, 63]   # the five the reel sorts


def sort_with_passes(a: list[int]) -> list[list[int]]:
    """
    The same algorithm, recording the array after each pass.

    A copy of the loop rather than a wrapper around `selection_sort`, because the point
    here is to see the boundary move: everything left of `i` is finished and will never
    be touched again, which is the one thing selection sort can promise and bubble and
    insertion sort cannot.
    """
    a = list(a)
    frames = [list(a)]
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
        frames.append(list(a))
    return frames


def counts(a: list[int]) -> tuple[int, int]:
    """`(comparisons, swaps)` for sorting `a`. Counted by running it, not by formula."""
    a = list(a)
    comparisons = swaps = 0
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            comparisons += 1
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
        swaps += 1
    return comparisons, swaps


def bubble_swaps(a: list[int]) -> int:
    """
    Swaps bubble sort needs on the same input, for contrast.

    Not part of the reel and not an implementation anyone should copy — it is here only
    because "fewest swaps of any simple sort" is a comparative claim, and a comparative
    claim with nothing to compare against cannot be checked. Checking it is what showed
    the claim needs its "in the worst case" back.
    """
    a = list(a)
    swaps = 0
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
    return swaps


def main() -> None:
    frames = sort_with_passes(VALUES)

    print(f'\n{VALUES}\n')
    for i, row in enumerate(frames):
        if i == 0:
            print(f'  start   {row}')
        else:
            # Everything left of the boundary is finished for good.
            done = '  '.join(f'{v:>2}' for v in row[:i])
            rest = '  '.join(f'{v:>2}' for v in row[i:])
            print(f'  pass {i}  [{done} | {rest}]')
    print(f'\n  sorted  {frames[-1]}\n')

    n = len(VALUES)
    for name, data in (
        ('already sorted', sorted(VALUES)),
        ('reversed', sorted(VALUES, reverse=True)),
        ('as the reel has it', VALUES),
    ):
        c, s = counts(data)
        print(f'  {name:<20} {c:>2} comparisons   {s} swaps')

    print(f'\n  {"input":<20} {"selection":>10} {"bubble":>9}')
    for name, data in (
        ('already sorted', sorted(VALUES)),
        ("the reel's order", VALUES),
        ('reversed', sorted(VALUES, reverse=True)),
    ):
        print(f'  {name:<20} {counts(data)[1]:>10} {bubble_swaps(data):>9}')

    print(
        f'\n  Selection sort swaps exactly {n - 1} times whatever you give it, because the swap\n'
        f'  on the last line is unconditional — when the smallest remaining value is already\n'
        f'  in place, the array swaps a slot with itself.\n'
        f'\n  So "fewest swaps of any simple sort" needs its "in the worst case" back. On an\n'
        f'  already-sorted array bubble sort does none at all. What selection sort guarantees\n'
        f'  is a CEILING: {n - 1} swaps on the worst input there is, where bubble sort does\n'
        f'  {bubble_swaps(sorted(VALUES, reverse=True))}. That is the real case for it, on hardware where a write costs.\n'
    )


# ── the claims above, checked ────────────────────────────────────────────────────

# It sorts, and it sorts in place, returning the same list it was handed.
_a = list(VALUES)
assert selection_sort(_a) == sorted(VALUES)
assert _a == sorted(VALUES), 'selection_sort should sort in place'

# CLAIM 1: exactly n-1 swaps, always. The swap on the last line is unconditional — when
# the smallest remaining value is already in place the array swaps a slot with itself —
# so the count is a property of the length and nothing else.
for _data in ([], [1], sorted(VALUES), sorted(VALUES, reverse=True), VALUES, [7] * 6):
    _, _swaps = counts(_data)
    assert _swaps == max(0, len(_data) - 1), _data

# CLAIM 2: it never speeds up. Sorted, reversed and shuffled all cost the same.
_expected = len(VALUES) * (len(VALUES) - 1) // 2
assert {counts(d)[0] for d in (sorted(VALUES), sorted(VALUES, reverse=True), VALUES)} == {_expected}

# The comparative half of claim 1, stated correctly. Selection sort wins on the WORST
# input and loses on the best one, which is the whole nuance:
assert counts(sorted(VALUES, reverse=True))[1] < bubble_swaps(sorted(VALUES, reverse=True))
assert counts(sorted(VALUES))[1] > bubble_swaps(sorted(VALUES)) == 0

# The sorted region really is final — once a value is placed it never moves again.
_frames = sort_with_passes(VALUES)
for _i, _row in enumerate(_frames[1:], 1):
    assert _row[:_i] == _frames[-1][:_i], 'a placed value moved again'

# Edge cases the five-element demo never reaches.
assert selection_sort([]) == []
assert selection_sort([1]) == [1]
assert selection_sort([3, 3, 3]) == [3, 3, 3]
assert selection_sort([2, 1]) == [1, 2]

if __name__ == '__main__':
    main()
