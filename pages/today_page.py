import tkinter as tk
from widgets.ring_progress import RingProgress

class TodayPage(tk.Frame):

    def __init__(self, parent, colors, fonts):
        super().__init__(parent, bg=colors["background"])
        self.parent = parent
        self.colors = colors
        self.fonts = fonts
        self.calories_consumed = 650
        self.calories_goal = 2000
        self.protein_consumed = 100
        self.protein_goal = 150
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
        summary_frame=tk.Frame(
            master=self,
            bg=self.colors["background"]
        )
        summary_frame.pack(
            fill="x",
            pady=(0,16)
        )
        calories_card=self._create_card(summary_frame, 0, 0)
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
            background=self.colors["surface"],
            fg=self.colors["text"],
            font=self.fonts["logo"],
            padx=20,
            pady=16,
            anchor="w"
        ).grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=(8,20),
            pady=(16, 8)
        )
        RingProgress(
            calories_card,
            self.colors["surface"],
            self.colors["progress_track"],
            self.colors["calories"],
            value=self._calculate_progress(self.calories_consumed, self.calories_goal),
            size=180
            ).grid(
                row=2,
                column=0,
                pady=(16, 8)
            )
        protein_card=self._create_card(summary_frame, 0, 1)
        tk.Label(
            protein_card,
            text="Protein",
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
            protein_card,
            text=f"{self.protein_consumed} / {self.protein_goal} g",
            background=self.colors["surface"],
            fg=self.colors["text"],
            font=self.fonts["logo"],
            padx=20,
            pady=16,
            anchor="w"
        ).grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=(8,20),
            pady=(16, 8)
        )
        RingProgress(
            protein_card,
            self.colors["surface"],
            self.colors["progress_track"],
            self.colors["protein"],
            value=self._calculate_progress(self.protein_consumed, self.protein_goal),
            size=180
        ).grid(
            row=2,
            column=0,
            pady=(16, 8)
        )
        protein_card.columnconfigure(0, weight=1)
        calories_card.columnconfigure(0, weight=1)
        summary_frame.columnconfigure(0, weight=1, uniform="summary")
        summary_frame.columnconfigure(1, weight=1, uniform="summary")

    def _create_card(self, parent, row, column):
        card = tk.Frame(
            master=parent,
            bg=self.colors["surface"],
            highlightbackground=self.colors["border"],
            highlightthickness=1,
            bd=0
        )
        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            pady=(0,16)
        )
        return card

    def _calculate_progress(self, consumed, goal):
        if goal <= 0:
            return 0
        percent = (consumed / goal) * 100
        percent = min(100, percent)
        return percent