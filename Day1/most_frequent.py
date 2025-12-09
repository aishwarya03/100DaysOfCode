# Given an array of elements, return the element that appears most frequently.
# There will always be a single most frequent element.
from collections import Counter
def most_frequent(arr):
    seen = {}
    for item in arr:
        if item not in seen:
            seen[item] = 1
        else:
            seen[item] += 1
    print(seen)
    print(max(seen, key=seen.get))


def most_frequent_1(arr):
    print( Counter(arr).most_common(1)[0][0])


most_frequent_1([2, 3, 5, 2, 6, 3, 2, 7, 2, 9])
most_frequent([True, False, "False", "True", False])