def min_removals_for_psp(s: str) -> int:
    open_count = 0
    removals = 0

    for char in s:
        if char == '(':
            open_count += 1
        elif char == ')':
            if open_count > 0:
                open_count -= 1  # Нашли пару
            else:
                removals += 1  # Лишняя закрывающая скобка

    # В конце все оставшиеся открытые скобки тоже лишние
    removals += open_count
    return removals


if __name__ == "__main__":
    string_s = input().strip()
    print(min_removals_for_psp(string_s))
