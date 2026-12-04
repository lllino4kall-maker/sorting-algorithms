def bubble_sort(arr):
    """Сортировка пузырьком."""
    result = arr.copy()
    n = len(result)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


def merge_sort(arr):
    """Сортировка слиянием."""
    if len(arr) <= 1:
        return arr.copy()

    middle = len(arr) // 2

    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])

    return merge(left, right)


def merge(left, right):
    """Объединение двух отсортированных списков."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def quick_sort(arr):
    """Быстрая сортировка."""
    result = arr.copy()

    def partition(low, high):
        pivot = result[(low + high) // 2]
        i = low
        j = high

        while True:
            while result[i] < pivot:
                i += 1

            while result[j] > pivot:
                j -= 1

            if i >= j:
                return j

            result[i], result[j] = result[j], result[i]
            i += 1
            j -= 1

    def sort(low, high):
        if low < high:
            p = partition(low, high)
            sort(low, p)
            sort(p + 1, high)

    if len(result) > 1:
        sort(0, len(result) - 1)

    return result
numbers = [8, 3, 5, 1, 9, 2]

print("Bubble:", bubble_sort(numbers))
print("Merge:", merge_sort(numbers))
print("Quick:", quick_sort(numbers))
