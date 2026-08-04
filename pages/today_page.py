import tkinter as tk
from widgets.ring_progress import RingProgress
from datetime import date
from tkinter import ttk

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
        header_frame=tk.Frame(
            self,
            bg=self.colors["background"]
        )
        header_frame.pack(
            fill="x",
            pady=(0,16)
        )
        header_frame.columnconfigure(0, weight=1)
        left_header=tk.Frame(
            header_frame,
            bg=self.colors["background"]
        )
        left_header.pack(
            side="left",
            anchor="w",
            pady=(0,16)
        )
        today=date.today()
        tk.Label(
            left_header,
            text="Today",
            bg=self.colors["background"],
            fg=self.colors["text"],
            font=self.fonts["page_title"],
        ).pack(
            anchor="w",
            pady=(0,2)
        )
        tk.Label(
            left_header,
            text=today.strftime("%A, %d %B"),
            bg=self.colors["background"],
            fg=self.colors["muted_text"],
            font=self.fonts["date_font"]
        ).pack(
            anchor="w",
            pady=(0,16)
        )
        right_header=tk.Frame(
            header_frame,
            bg=self.colors["background"]
        )
        right_header.pack(
            fill="x",
            side="right",
            anchor="s",
            pady=(0,16)
        )
        add_meal_button=ttk.Button(
            right_header,
            text="Add meal",
            style="Navigation.TButton",
            command=self._add_meal
        )
        add_meal_button.pack(
            side="right",
            anchor="s",
            padx=(0,12)
        )
        summary_frame=tk.Frame(
            master=self,
            bg=self.colors["background"]
        )
        summary_frame.pack(
            fill="x",
            pady=(0,16)
        )
        calories_card=self._create_card(summary_frame, self.colors["calories_background"], 0, 0, (0,8))
        self._create_summary_card(
            calories_card, 
            "Calories",
            self.colors["calories_background"], 
            self.colors["calories"], 
            self.calories_consumed,
            self.calories_goal, 
            "kcal", 
            0, 
            (20,8)
        )
        protein_card=self._create_card(summary_frame, self.colors["protein_background"], 0, 1, (8,0))
        self._create_summary_card(
            protein_card,
            "Protein",
            self.colors["protein_background"],
            self.colors["protein"],
            self.protein_consumed,
            self.protein_goal,
            "g",
            0,
            (8,20)
        )
        protein_card.columnconfigure(0, weight=1)
        calories_card.columnconfigure(0, weight=1)
        summary_frame.columnconfigure(0, weight=1, uniform="summary")
        summary_frame.columnconfigure(1, weight=1, uniform="summary")

    def _create_card(self, parent, color, row, column, padx):
        card = tk.Frame(
            master=parent,
            bg=color,
            highlightbackground=self.colors["border"],
            highlightthickness=1,
            bd=0
        )
        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            pady=(0,16),
            padx=padx
        )
        return card

    def _calculate_progress(self, consumed, goal):
        if goal <= 0:
            return 0
        percent = (consumed / goal) * 100
        percent = min(100, percent)
        return percent

    def _create_summary_card(
            self,
            card,
            name,
            card_color,
            value_color,
            consumed,
            goal,
            unit,
            column,
            padx
            ):
        tk.Label(
            card,
            text=name,
            background=card_color,
            fg=value_color,
            font=self.fonts["card_title"],
            padx=20,
            pady=16,
            anchor="w"
        ).grid(
            row=0,
            column=column,
            sticky="w",
            padx=padx,
            pady=(16,8)
        )
        tk.Label(
            card,
            text=f"{consumed} / {goal} {unit}",
            background=card_color,
            fg=self.colors["text"],
            font=self.fonts["card_value"],
            pady=16,
            anchor="center"
        ).grid(
            row=1,
            column=column,
            sticky="nsew",
            padx=padx,
            pady=(16, 8)
        )
        RingProgress(
            card,
            card_color,
            self.colors["progress_track"],
            value_color,
            self.colors["text"],
            value=self._calculate_progress(consumed, goal),
            size=180
            ).grid(
                row=2,
                column=column,
                pady=(16, 8)
            )

    def _add_meal(self):
        print("Add meal")
        