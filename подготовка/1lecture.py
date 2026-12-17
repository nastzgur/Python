n = 5
def sum_1(n):
    if n == 1:
        return 1
    return sum_1(n-1) + n

def sum_2(n):
    s = 0
    for i in range(1, n+1):
        s += i
    return s

print(sum_1(n))
print(sum_2(n))