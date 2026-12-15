def baseline(a):
    deviations = []
    for x in a:
        deviations.append(abs(x - 10))
    return sum(deviations)


if __name__ == "__main__":
    measurements = [8, 13, 10, 6]
    print(baseline(measurements))
