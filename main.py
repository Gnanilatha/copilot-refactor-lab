"""Sorting and numeric utility functions."""


def bubble_sort(values):
    """Sort a list of values in place using bubble sort."""
    # This bubble_sort function has been refactored.
    end = len(values)

    while end > 1:
        last_swap = 0

        for i in range(end - 1):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                last_swap = i + 1

        if last_swap == 0:
            break

        end = last_swap

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers in an iterable."""
    # This sum_of_squares function has been simplified.
    return sum(number * number for number in numbers)
