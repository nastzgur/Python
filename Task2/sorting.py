import time
import matplotlib.pyplot as plt
import math

from random_lin_reg import random_list, lin_reg
from sort_algorithms import selection_sort, bubble_sort, insertion_sort
from sort_algorithms import merge_sort, quick_sort
from sort_algorithms import quick_sort_median, radix_sort


def check_sort(function):
    print(function.__name__)
    for i in range(1, 4):
        lst = random_list(50)
        original = lst.copy()
        result = function(lst)
        print("Sorted:", result == sorted(original),
              "Input unchanged:", lst == original)


def measure(function, sizes, repeats=3):
    avg_times = []

    for n in sizes:
        lst = random_list(n)
        total = 0

        for i in range(repeats):
            start = time.perf_counter()
            function(lst)
            end = time.perf_counter()

            total += end - start

        avg_times.append(total / repeats)
    return avg_times


def measure_sorted(function, sizes, repeats=5):
    avg_times = []

    for n in sizes:
        lst = list(range(n))
        total = 0

        for i in range(repeats):
            start = time.perf_counter()
            function(lst)
            end = time.perf_counter()

            total += end - start

        avg_times.append(total / repeats)
    return avg_times


def log_log(sizes, avg_times):
    log_size = [math.log(n) for n in sizes]
    log_times = [math.log(t) for t in avg_times]

    m, k = lin_reg(log_size, log_times)
    print("k =", round(k, 3))

    return log_size, log_times, k


check_sort(selection_sort)
check_sort(bubble_sort)
check_sort(insertion_sort)
check_sort(merge_sort)
check_sort(quick_sort)
check_sort(quick_sort_median)
check_sort(radix_sort)

# Exercise 1: O(n^2) algorithms

sizes = list(range(2000, 10001, 600))

avg_selection = measure(selection_sort, sizes)
avg_insertion = measure(insertion_sort, sizes)
avg_bubble = measure(bubble_sort, sizes)

print("Selection:")
log_s, log_t_sel, k_sel = log_log(sizes, avg_selection)
print("Insertion:")
log_s, log_t_ins, k_ins = log_log(sizes, avg_insertion)
print("Bubble:")
log_s, log_t_bub, k_bub = log_log(sizes, avg_bubble)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(sizes, avg_selection, "o", label="selection")
plt.plot(sizes, avg_insertion, "o", label="insertion")
plt.plot(sizes, avg_bubble, "o", label="bubble")
plt.xlabel("List size")
plt.ylabel("Average time of 3 runs (s)")
plt.title("Running times for O(n^2) algorithms")
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(log_s, log_t_sel, "o", label=f"selection k = {k_sel:.3f}")
plt.plot(log_s, log_t_ins, "o", label=f"insertion k = {k_ins:.3f}")
plt.plot(log_s, log_t_bub, "o", label=f"bubble k = {k_bub:.3f}")
plt.xlabel("Log of list size")
plt.ylabel("Log of average time")
plt.title("Log-log plots for O(n^2) algorithms")
plt.legend()

plt.savefig("figure3.1.png")
plt.show()

# Exercise 2: O(n log n) algorithms

sizes_2 = list(range(10000, 150001, 10000))

avg_merge = measure(merge_sort, sizes_2, 5)
avg_quick = measure(quick_sort, sizes_2, 5)

plt.figure()
plt.plot(sizes_2, avg_merge, "o", label="merge")
plt.plot(sizes_2, avg_quick, "o", label="quick")
plt.xlabel("List size")
plt.ylabel("Average time of 5 runs (s)")
plt.title("Running times for n*log(n) algorithms")
plt.legend()
plt.savefig("figure3.2.png")
plt.show()

# VG exercises: quick sort improvement and radix sort

avg_median = measure(quick_sort_median, sizes_2, 5)
avg_radix = measure(radix_sort, sizes_2, 5)

plt.figure()
plt.plot(sizes_2, avg_quick, "o", label="quick")
plt.plot(sizes_2, avg_median, "o", label="quick (median)")
plt.plot(sizes_2, avg_radix, "o", label="radix")
plt.xlabel("List size")
plt.ylabel("Average time of 5 runs (s)")
plt.title("Quick sort, quick sort (median) and radix sort")
plt.legend()
plt.savefig("figure3.3.png")
plt.show()

# Sorted lists, small sizes because of the recursion limit in Python

sizes_3 = list(range(100, 801, 50))

avg_quick_sorted = measure_sorted(quick_sort, sizes_3)
avg_median_sorted = measure_sorted(quick_sort_median, sizes_3)

plt.figure()
plt.plot(sizes_3, avg_quick_sorted, "o", label="quick")
plt.plot(sizes_3, avg_median_sorted, "o", label="quick (median)")
plt.xlabel("List size")
plt.ylabel("Average time of 5 runs (s)")
plt.title("Quick sort on sorted lists")
plt.legend()
plt.savefig("figure3.4.png")
plt.show()
