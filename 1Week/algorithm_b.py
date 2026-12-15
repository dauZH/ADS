def algorithm_b(n):
    count = 0
    i = 1
    while i < n:
        i *= 2
        count += 1
    return count


if __name__ == "__main__":
    print("n = 12:", algorithm_b(12))
    print("n = 100:", algorithm_b(100))
