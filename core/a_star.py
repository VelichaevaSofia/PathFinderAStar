import heapq
from math import sqrt

def heuristic(a, b):
    # манхэттенская расстояние (эвристика)
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) #Оценка стоимости от клетки n до цели (эвристика)

def a_star_search(grid):
    start = grid.start
    goal = grid.goal
    if not start or not goal:
        return [], 0

    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0} #реальная стоимость пути от старта до клетки n
    f_score = {start: heuristic(start, goal)}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            # восстановление пути
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            path_cost = g_score[goal]
            return path, path_cost

        for neighbor in grid.neighbors(*current):
            tentative_g = g_score[current] + grid.get_cost(*neighbor)
            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f = tentative_g + heuristic(neighbor, goal)
                f_score[neighbor] = f
                heapq.heappush(open_set, (f, neighbor))

    return [], 0  # путь не найден