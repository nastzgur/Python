def threesum_brute(lst, sum=0):
    unq_pair = set()
    for i in range(len(lst) - 2):
        v1 = lst[i]
        for j in range(i + 1, len(lst) - 1):
            v2 = lst[j]
            for k in range(j + 1, len(lst)):
                v3 = lst[k]
                if v1 + v2 + v3 == sum:
                    unq_pair.add(tuple(sorted((v1, v2, v3))))
    return list(unq_pair)


def threesum_pointers(lst, sum = 0):
    sorted_lst = sorted(lst)
    result = set()
    for i in range(len(sorted_lst)):
        second = i + 1
        third = len(sorted_lst) - 1
        while second < third:
            sum_sorted_lst = sorted_lst[i] + sorted_lst[second] + sorted_lst[third]
            if sum_sorted_lst == sum:
                result.add((sorted_lst[i], sorted_lst[second], sorted_lst[third]))
                second += 1
                third -= 1
            elif sum_sorted_lst < sum:
                second += 1
            else:
                third -= 1
    return list(result)


def threesum_caching(lst, sum=0):
    result = set()
    for i in range(len(lst)):
        x = lst[i]
        seen = set()
        for j in range(i + 1, len(lst)):
            y = lst[j]
            needed = sum - x - y
            if needed in seen:
                result.add(tuple(sorted((x, y, needed))))
            seen.add(y)
    return list(result)