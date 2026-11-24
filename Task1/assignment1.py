import time
import matplotlib.pyplot as plt
import math

from random_lin_reg import random_list, lin_reg
from threesum import threesum_brute, threesum_pointers
from threesum import threesum_caching

sizes = list(range(250, 811, 40))


def cyclefor(function):
    print(function.__name__)
    for i in range(1, 4):
        lst = random_list(15)
        print("Your", i, "list")
        print(lst)
        print(function(lst))


cyclefor(threesum_brute)
cyclefor(threesum_pointers)
cyclefor(threesum_caching)


def measure(function, sizes, repeats = 5):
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


def log_log(sizes, avg_times):
    log_size = [math.log(n) for n in sizes]
    log_times = [math.log(t) for t in avg_times]

    m, k = lin_reg(log_size, log_times)
    print("k =", round(k, 3))

    fit_y = [m + k * x for x in log_size]

    return log_size, log_times, fit_y, k


runs = []

for run in range(3):
    times = []
    for n in sizes:
        lst = random_list(n)
        start = time.perf_counter()
        threesum_brute(lst)
        end = time.perf_counter()
        times.append(end - start)
    runs.append(times)
    print("Run", run + 1, "done")

plt.figure()

for r, times in enumerate(runs[:3]):
    plt.plot(sizes, times, "o", label=f"Run {r + 1}")
plt.legend()
plt.xlabel("List size")
plt.ylabel("Time (s)")
plt.title("3 separate runs")
plt.savefig("figure1.1.png")
plt.show()

avg_times = measure(threesum_brute, sizes)

plt.figure()
plt.plot(sizes, avg_times, "o-")
plt.xlabel("List size")
plt.ylabel("Average time (s)")
plt.title("Average execution time")
plt.savefig("figure1.2.png")
plt.show()

log_size, log_times, fit_y, k = log_log(sizes, avg_times)

plt.figure()
plt.plot(log_size, log_times, "o", label="Log-log data")
plt.plot(log_size, fit_y, "-", label=f"Linear fit (k = {k:.3f})")
plt.xlabel("Log of list size")
plt.ylabel("Log of average time")
plt.title("Log-log plot")
plt.legend()
plt.savefig("figure1.3.png")
plt.show()


sizes_1 = list(range(1000, 5500, 300))

avg_pointers = measure(threesum_pointers, sizes_1)
avg_caching = measure(threesum_caching, sizes_1)

plt.figure()
plt.plot(sizes_1, avg_pointers, "o-", label="Two-Pointers")
plt.plot(sizes_1, avg_caching, "o-", label="Caching")
plt.xlabel("List size")
plt.ylabel("Average time (s)")
plt.title("Two-Pointers vs Caching")
plt.legend()
plt.savefig("figure2.1.png")
plt.show()

print("Two-Pointers:")
log_s_p, log_t_p, fit_p, k_p = log_log(sizes_1, avg_pointers)

print("Caching:")
log_s_c, log_t_c, fit_c, k_c = log_log(sizes_1, avg_caching)

plt.figure()
plt.plot(log_s_p, log_t_p, "o", label="Two-Pointers data")
plt.plot(log_s_p, fit_p, "-", label=f"Two-Pointers fit (k = {k_p:.3f})")
plt.plot(log_s_c, log_t_c, "o", label="Caching data")
plt.plot(log_s_c, fit_c, "-", label=f"Caching fit (k = {k_c:.3f})")
plt.xlabel("Log of list size")
plt.ylabel("Log of average time")
plt.title("Log-log plot: Two-Pointers vs Caching")
plt.legend()
plt.savefig("figure2.2.png")
plt.show()
