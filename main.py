import tkinter as tk
from ui.gui import PathFinderGUI

if __name__ == "__main__":
    root = tk.Tk()
    app = PathFinderGUI(root)
    root.mainloop()