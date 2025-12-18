import tkinter as tk
from tkinter import ttk
from core.grid import Grid
from core.a_star import a_star_search
from utils.constants import COLORS, OBSTACLE, ROAD, GROUND, SAND, CELL_TYPES

class PathFinderGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PathFinder A*")

        self.rows, self.cols = 10, 10
        self.cell_size = 30
        self.grid = Grid(self.rows, self.cols)
        self.drawing_mode = GROUND
        self.start_set = False
        self.goal_set = False

        # панель инструментов
        toolbar = ttk.Frame(root)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        ttk.Button(toolbar, text="Start", command=self.set_start_mode).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Goal", command=self.set_goal_mode).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Obstacle", command=lambda: self.set_draw_mode(OBSTACLE)).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Road", command=lambda: self.set_draw_mode(ROAD)).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Ground", command=lambda: self.set_draw_mode(GROUND)).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Sand", command=lambda: self.set_draw_mode(SAND)).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Find Path", command=self.run_a_star).pack(side=tk.LEFT, padx=10)
        ttk.Button(toolbar, text="Clear", command=self.clear_grid).pack(side=tk.LEFT, padx=2)

        self.status_label = ttk.Label(toolbar, text="Click cells to draw. Set Start and Goal first")
        self.status_label.pack(side=tk.RIGHT, padx=10)

        self.canvas = tk.Canvas(
            root,
            width=self.cols * self.cell_size,
            height=self.rows * self.cell_size,
            bg="white"
        )
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_click)

        self.draw_grid()

    def set_draw_mode(self, mode):
        self.drawing_mode = mode
        self.start_set = False
        self.goal_set = False

    def set_start_mode(self):
        self.set_draw_mode("start")

    def set_goal_mode(self):
        self.set_draw_mode("goal")

    def on_click(self, event):
        col = event.x // self.cell_size
        row = event.y // self.cell_size
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            return

        if self.drawing_mode == "start":
            self.grid.start = (row, col)
            self.start_set = True
            self.status_label.config(text="Start set. Now set Goal")
        elif self.drawing_mode == "goal":
            self.grid.goal = (row, col)
            self.goal_set = True
            self.status_label.config(text="Goal set. Now draw terrain or Find Path")
        else:
            self.grid.set_cell(row, col, self.drawing_mode)
        self.draw_grid()

    def draw_grid(self):
        self.canvas.delete("all")
        for r in range(self.rows):
            for c in range(self.cols):
                x1 = c * self.cell_size
                y1 = r * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                cell_type = self.grid.grid[r][c]
                color = COLORS[cell_type]

                #старт цель
                if (r, c) == self.grid.start:
                    color = "blue"
                elif (r, c) == self.grid.goal:
                    color = "red"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

    def run_a_star(self):
        if not self.grid.start or not self.grid.goal:
            self.status_label.config(text="Set Start and Goal first!")
            return

        path, cost = a_star_search(self.grid)
        if path:
            self.status_label.config(text=f"Path found! Length = {cost:.1f}")
            #путь
            for r, c in path:
                if (r, c) not in [self.grid.start, self.grid.goal]:
                    x1 = c * self.cell_size
                    y1 = r * self.cell_size
                    x2 = x1 + self.cell_size
                    y2 = y1 + self.cell_size
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="yellow", outline="orange")
        else:
            self.status_label.config(text="No path found!")

    def clear_grid(self):
        self.grid = Grid(self.rows, self.cols)
        self.start_set = False
        self.goal_set = False
        self.status_label.config(text="Grid cleared")
        self.draw_grid()