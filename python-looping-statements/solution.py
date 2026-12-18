def countdown_with_skip(start: int) -> list:
    L = []
    while start >= 1:
        if start == 3:
            start -= 1
            continue
        L.append(start)
        start -= 1
    return L


def find_first_negative(numbers: list) -> int | None:
    i = 0
    while i < len(numbers):
        if numbers[i] < 0:
            break
        i += 1
    else:
        return None

    return numbers[i]


def sum_with_index(numbers: list) -> dict:
    result = {}
    total = 0

    for index, num in enumerate(numbers):
        total += num
        result[index] = total

    return result


def manual_iteration_trace(items: list) -> list:
    iterator = iter(items)
    result = []

    while True:
        try:
            value = next(iterator)
            result.append(value)
        except StopIteration:
            break

    return result
