def find_substring_indices(s, t):
    indices = []
    start = 0
    while True:
        idx = s.find(t, start)
        if idx == -1:
            break
        indices.append(idx)
        start = idx + 1  # ищем перекрывающиеся вхождения
    return indices

if __name__ == "__main__":
    s = input().strip()
    t = input().strip()
    result = find_substring_indices(s, t)
    print(" ".join(map(str, result)))
