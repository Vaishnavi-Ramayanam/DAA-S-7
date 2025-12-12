from collections import Counter

def sort_by_frequency(arr):
    freq = Counter(arr)
    arr = list(freq.keys())
    arr.sort(key=lambda x: (freq[x], x))   # sort by (frequency, alphabetical)
    return arr

arr = ["Ramesh", "Mahesh", "Mahesh", "Ramesh"]
result = sort_by_frequency(arr)
print(result)
