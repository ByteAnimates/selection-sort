# Selection Sort — O(n²)
# As shown in the reel: https://www.facebook.com/reel/1206263831677136
# Generated from the episode; edits here are overwritten. See the README.

def selection_sort(a):
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a
