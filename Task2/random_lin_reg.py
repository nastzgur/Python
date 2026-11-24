import random 

def random_list(n):
    return [random.randint(-10 * n, 10 * n) for _ in range(n)]


def lin_reg(x, y):
    x1 = sum(x) / len(x)
    y1 = sum(y) / len(y)
    top = 0
    bottom = 0

    for i in range(len(x)):
        top += (x[i] - x1) * (y[i] - y1)
        bottom += (x[i] - x1) ** 2
    k = top / bottom
    m = y1 - k * x1
    return m, k