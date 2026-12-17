from timeit import repeat


def algorithm_a(n):
    return n + 1


def measure_time(func, n, number):
    times = repeat(lambda: func(n), repeat=3, number=number)
    return min(times) / number * 1_000_000


if __name__ == "__main__":
    print(algorithm_a(12))
    for n in [100, 200, 400]:
        print(n, measure_time(algorithm_a, n, 1000))