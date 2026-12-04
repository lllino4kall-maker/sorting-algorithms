def nearest_smaller(arr):
    n = len(arr)
    ans = [-1] * n
    stack = []  # Храним индексы элементов

    # Идем справа налево
    for i in range(n - 1, -1, -1):
        # Пока стек не пуст и верхний элемент больше или равен текущему
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()

        # Если стек не пуст, верхний элемент - ближайший меньший справа
        if stack:
            ans[i] = arr[stack[-1]]

        # Добавляем текущий индекс в стек
        stack.append(i)

    return ans


if __name__ == "__main__":
    n = int(input().strip())
    if n > 0:
        arr = list(map(int, input().split()))
        result = nearest_smaller(arr)
        print(" ".join(map(str, result)))