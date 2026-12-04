import sys
import heapq


def solve_task1():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    # Считываем N, M, K, C
    N = int(input_data[0])
    M = int(input_data[1])
    K = int(input_data[2])
    C = int(input_data[3])

    idx = 4

    # Считываем K номеров городов
    cities = []
    for _ in range(K):
        cities.append(int(input_data[idx]))
        idx += 1

    # Строим граф (список смежности)
    graph = {i: [] for i in range(1, N + 1)}
    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx + 1])
        t = int(input_data[idx + 2])
        idx += 3
        graph[u].append((v, t))
        graph[v].append((u, t))

    # Алгоритм Дейкстры от столицы C
    INF = float('inf')
    dist = {i: INF for i in range(1, N + 1)}
    dist[C] = 0

    pq = [(0, C)]  # (время, вершина)

    while pq:
        current_time, u = heapq.heappop(pq)

        if current_time > dist[u]:
            continue

        for v, weight in graph[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))

    # Собираем результат только для заданных городов
    results = []
    for city in cities:
        results.append((city, dist[city]))

    # Сортируем по времени прибытия, при равенстве - по номеру города
    results.sort(key=lambda x: (x[1], x[0]))

    # Выводим
    for city, time in results:
        print(f"{city} {time}")


if __name__ == "__main__":
    solve_task1()