def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count


if __name__ == "__main__":
    print(count_positive([-3, 5, 0, 7, -2, 4]))
    print(count_positive([]))
    print(count_positive([-1, -8, -4]))

    numbers = [0, -3, 1, 5, 2, 0, 3, 7, 4, -2, 5, 4]
    print(count_positive(numbers))
