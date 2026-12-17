from timeit import repeat


def algorithm_b(n):
    count = 0
    i = 1
    while i < n:
        i *= 2
        count += 1
    return count


def measure_time(func, n, number):
    times = repeat(lambda: func(n), repeat=3, number=number)
    return min(times) / number * 1_000_000


if __name__ == "__main__":
    print("n = 12:", algorithm_b(12))
    print("n = 100:", algorithm_b(100))
    for n in [100, 200, 400]:
        print(n, measure_time(algorithm_b, n, 1000))
