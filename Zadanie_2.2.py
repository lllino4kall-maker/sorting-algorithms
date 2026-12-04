def find_cyclic_shift(s: str, t: str) -> int:
    n = len(s)

    # Если длины разные, циклический сдвиг невозможен
    if n != len(t):
        return -1

    # Если строки уже равны, сдвиг равен 0
    if s == t:
        return 0

    # Удваиваем строку S. Любой циклический сдвиг S будет подстрокой в S+S
    doubled = s + s
    min_k = float('inf')
    start = 1  # Начинаем с 1, так как 0 мы уже проверили (s == t)

    while True:
        # Ищем вхождение строки T в удвоенную строку
        p = doubled.find(t, start)

        # Если не нашли, или нашли за пределами первого блока (p >= n), выходим
        if p == -1 or p >= n:
            break

        # Вычисляем сдвиг вправо.
        # Если T начинается с индекса p, то сдвиг вправо = n - p
        k = n - p
        if k < min_k:
            min_k = k

        start = p + 1  # Ищем следующие вхождения (на случай, если их несколько)

    # Если min_k так и остался бесконечным, значит T не является сдвигом S
    return min_k if min_k != float('inf') else -1


if __name__ == "__main__":
    # Читаем строки S и T
    string_s = input().strip()
    string_t = input().strip()

    # Выводим результат
    result = find_cyclic_shift(string_s, string_t)
    print(result)
