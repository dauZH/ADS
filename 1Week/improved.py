def improved(a):
    total = 0
    for x in a:
        total += abs(x - 10)
    return total


if __name__ == "__main__":
    measurements = [8, 13, 10, 6]
    print(improved(measurements))
