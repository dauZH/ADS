def algorithm_d(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count


if __name__ == "__main__":
    print(algorithm_d(12))
