def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count


if __name__ == "__main__":
    numbers = [0, -3, 1, 5, 2, 0, 3, 7, 4, -2, 5, 4]
    print(count_positive(numbers))
