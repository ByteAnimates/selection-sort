# Selection Sort

**O(n²)** · [Watch the reel](https://www.facebook.com/reel/1206263831677136)

The working code from the [@ByteAnimates](https://www.facebook.com/ByteAnimates) reel.

```bash
python3 selection_sort.py
python3 main.py
python3 test_selection_sort.py
```

No dependencies. Python 3.9+.

### `selection_sort.py`

```python
def selection_sort(a):
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a
```

### Files

| | |
| --- | --- |
| `main.py` | run this — the demo, with real inputs and the claims asserted |
| `selection_sort.py` | the reel snippet, generated from the episode |
| `test_selection_sort.py` | the properties, checked — they survive a rewrite |

---

The snippet above is generated from the video itself — what you read is byte-for-byte
what was typed on screen. A fix to it belongs in the episode, so open an issue and the
next reel carries it. Everything else here is hand-written and welcome as a pull request.
