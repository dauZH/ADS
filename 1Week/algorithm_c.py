from timeit import repeat


def algorithm_c(n):
    count = 0
    for i in range(n):
        count += 1
    return count


def measure_time(func, n, number):
    times = repeat(lambda: func(n), repeat=3, number=number)
    return min(times) / number * 1_000_000


if __name__ == "__main__":
    print("n = 12:", algorithm_c(12))
    for n in [100, 200, 400]:
        print(n, measure_time(algorithm_c, n, 100))
