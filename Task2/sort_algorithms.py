def selection_sort(lst):
    arr = lst.copy()
    for i in range(0, len(arr) - 1):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


def bubble_sort(lst):
    arr = lst.copy()
    for i in range(0, len(arr) - 1):
        for j in range(0, len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def insertion_sort(lst):
    arr = lst.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = key
    return arr


def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result += left[i:]
    result += right[j:]
    return result


def merge_sort(lst):
    if len(lst) <= 1:
        return lst.copy()
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    return merge(left, right)


def quick_sort(lst):
    if len(lst) <= 1:
        return lst.copy()
    pivot = lst[0]
    smaller = []
    equal = []
    bigger = []
    for x in lst:
        if x < pivot:
            smaller.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            bigger.append(x)
    return quick_sort(smaller) + equal + quick_sort(bigger)


def quick_sort_median(lst):
    if len(lst) <= 1:
        return lst.copy()
    first = lst[0]
    middle = lst[len(lst) // 2]
    last = lst[-1]
    pivot = sorted((first, middle, last))[1]
    smaller = []
    equal = []
    bigger = []
    for x in lst:
        if x < pivot:
            smaller.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            bigger.append(x)
    return quick_sort_median(smaller) + equal + quick_sort_median(bigger)


def radix_sort(lst):
    arr = lst.copy()
    if len(arr) == 0:
        return arr
    smallest = min(arr)
    for i in range(len(arr)):
        arr[i] = arr[i] - smallest
    biggest = max(arr)
    exp = 1
    while biggest // exp > 0:
        buckets = [[] for _ in range(10)]
        for x in arr:
            buckets[(x // exp) % 10].append(x)
        arr = []
        for bucket in buckets:
            arr += bucket
        exp = exp * 10
    for i in range(len(arr)):
        arr[i] = arr[i] + smallest
    return arr
