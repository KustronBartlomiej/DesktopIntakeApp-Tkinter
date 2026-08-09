import tkinter as tk
from tkinter import ttk

class AddMealPage(tk.Frame):

    def __init__(self, parent, colors, fonts, on_back):
        super().__init__(parent, bg=colors["surface"])
        self.parent=parent
        self.colors=colors
        self.fonts=fonts
        self.on_back=on_back
        self._build_ui()

    def _build_ui(self):
        meal_frame=tk.Frame(
            self.parent,
            bg=self.colors["surface"]
        )
        meal_frame.pack(
            fill="x",
            pady=(0,16)
        )
        tk.Label(
            meal_frame,
            bg=self.colors["surface"],
            fg=self.colors["text"],
            font=self.fonts["card_title"],
            text="Add meal"
        ).pack(
            anchor="w",
            pady=(0,2)
        )
        button=ttk.Button(
            meal_frame,
            text="Back",
            command=self.on_back
        )
        button.pack(
            anchor="s",
            pady=(2,0)
        )
