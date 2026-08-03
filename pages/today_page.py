import tkinter as tk
from tkinter import ttk

class TodayPage(tk.Frame):

    def __init__(self, parent, colors, fonts):
        super().__init__(parent, bg=colors["background"])
        self.parent = parent
        self.colors = colors
        self.fonts = fonts
        self.calories_consumed = 650
        self.calories_goal = 2000
        self._build_ui()

    def _build_ui(self):
        tk.Label(
            self,
            text="Today",
            bg=self.colors["background"],
            fg=self.colors["text"],
            font=self.fonts["page_title"],
        ).pack(
            anchor="w",
            pady=(0,16)
        )
        calories_card = self._create_card(self)
        tk.Label(
            calories_card,
            text="Calories",
            background=self.colors["surface"],
            fg=self.colors["text"],
            font=self.fonts["logo"],
            padx=20,
            pady=16,
            anchor="w"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=(20,8),
            pady=(16,8)
        )
        tk.Label(
            calories_card,
            text=f"{self.calories_consumed} / {self.calories_goal} kcal",
            background=self.colors["background"],
            fg=self.colors["text"],
            font=self.fonts["logo"],
            padx=20,
            pady=16,
            anchor="w"
        ).grid(
            row=0,
            column=1,
            sticky="e",
            padx=(8,20),
            pady=(16, 8)
        )
        calories_card.columnconfigure(0, weight=1)
        ttk.Progressbar(
            calories_card,
            style="Calories.Horizontal.TProgressbar",
            orient="horizontal",
            mode="determinate",
            maximum=100,
            value=self._calculate_progress(
                self.calories_consumed,
                self.calories_goal
            )
        ).grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=(0,16)
        )

    def _create_card(self, parent):
        card = tk.Frame(
            master=parent,
            bg=self.colors["surface"],
            highlightbackground=self.colors["border"],
            highlightthickness=1,
            bd=0
        )
        card.pack(
            fill="x",
            pady=(0,16)
        )
        return card

    def _calculate_progress(self, consumed, goal):
        if goal <= 0:
            return 0
        percent = (consumed / goal) * 100
        percent = min(100, percent)
        return percent