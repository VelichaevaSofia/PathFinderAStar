from utils.constants import OBSTACLE, ROAD, GROUND, SAND

class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = [[GROUND for _ in range(cols)] for _ in range(rows)]
        self.start = None
        self.goal = None

    def set_cell(self, row, col, cell_type):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.grid[row][col] = cell_type

    def get_cost(self, row, col):
        cell_type = self.grid[row][col]
        if cell_type == OBSTACLE:
            return float('inf')
        from config import MOVE_COST
        return MOVE_COST[cell_type]

    def is_valid(self, row, col):
        return 0 <= row < self.rows and 0 <= col < self.cols and self.grid[row][col] != OBSTACLE

    def neighbors(self, row, col):
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        result = []
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if self.is_valid(nr, nc):
                result.append((nr, nc))
        return result