import tracemalloc


def baseline(a):
    deviations = []
    for x in a:
        deviations.append(abs(x - 10))
    return sum(deviations)


def improved(a):
    total = 0
    for x in a:
        total += abs(x - 10)
    return total


def measure_memory(func, a):
    tracemalloc.start()
    try:
        func(a)
        current, peak = tracemalloc.get_traced_memory()
        return peak
    finally:
        tracemalloc.stop()


if __name__ == "__main__":
    for data in [[8, 13, 10, 6], [], [1, 20, 10]]:
        print(data, baseline(data), improved(data))

    for n in [1000, 10000]:
        a = list(range(n))
        print("n =", n)
        print("Baseline:", measure_memory(baseline, a))
        print("Improved:", measure_memory(improved, a))
