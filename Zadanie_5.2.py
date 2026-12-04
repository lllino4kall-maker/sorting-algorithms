import sys
import heapq


def solve_task2():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])

    idx = 2

    # Защита от нехватки данных
    if len(input_data) < 2 + M * 3:
        print("Ошибка: недостаточно данных для всех дорог. Проверьте ввод.")
        return

    graph = {i: [] for i in range(1, N + 1)}

    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx + 1])
        w = int(input_data[idx + 2])
        idx += 3
        graph[u].append((v, w))
        graph[v].append((u, w))

    best_vertex = -1
    best_max_dist = float('inf')

    for start in range(1, N + 1):
        dist = {i: float('inf') for i in range(1, N + 1)}
        dist[start] = 0
        pq = [(0, start)]

        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in graph[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))

        max_dist = max(dist.values())

        if max_dist < best_max_dist:
            best_max_dist = max_dist
            best_vertex = start

    print(best_vertex)


if __name__ == "__main__":
    solve_task2()