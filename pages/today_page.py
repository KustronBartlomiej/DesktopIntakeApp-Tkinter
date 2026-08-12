import tkinter as tk
from widgets.ring_progress import RingProgress
from datetime import date
from tkinter import ttk

class TodayPage(tk.Frame):

    def __init__(self, parent, colors, fonts, on_add_meal):
        super().__init__(parent, bg=colors["background"])
        self.parent = parent
        self.colors = colors
        self.fonts = fonts
        self.on_add_meal = on_add_meal
        self.calories_goal = 2000
        self.protein_goal = 150
        self.entries=[
            {"name": "Tofu", "weight": 100, "calories": 147, "protein": 70},
            {"name": "pinsa", "weight": 150, "calories": 250, "protein": 8}
        ]
        self.daily_intake = self._calculate_intake()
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
            style="Primary.TButton",
            command=self.on_add_meal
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
        calories_card=self._create_card(summary_frame, self.colors["calories_background"])
        calories_card.grid(row=0, column=0, padx=(0,8), sticky="nsew")
        self._create_summary_card(
            calories_card, 
            "Calories",
            self.colors["calories_background"], 
            self.colors["calories"], 
            self.daily_intake["daily_calories"],
            self.calories_goal, 
            "kcal", 
            (20,8)
        )
        protein_card=self._create_card(summary_frame, self.colors["protein_background"])
        protein_card.grid(row=0, column=1, padx=(8,0), sticky="nsew")
        self._create_summary_card(
            protein_card,
            "Protein",
            self.colors["protein_background"],
            self.colors["protein"],
            self.daily_intake["daily_protein"],
            self.protein_goal,
            "g",
            (8,20)
        )
        protein_card.columnconfigure(0, weight=1)
        calories_card.columnconfigure(0, weight=1)
        summary_frame.columnconfigure(0, weight=1, uniform="summary")
        summary_frame.columnconfigure(1, weight=1, uniform="summary")
        entries_card=self._create_card(self, self.colors["surface"])
        entries_card.pack(
            fill="x",
            pady=(0,16)
        )
        tk.Label(
            entries_card,
            text="Today's entries",
            bg=self.colors["surface"],
            fg=self.colors["text"],
            font=self.fonts["card_title"],
            anchor="w",
        ).pack(
            anchor="w",
            padx=20,
            pady=(16, 8)
        )
        self._render_entries(entries_card)

    def _create_card(self, parent, color):
        card = tk.Frame(
            master=parent,
            bg=color,
            highlightbackground=self.colors["border"],
            highlightthickness=1,
            bd=0
        )
        return card

    def _calculate_progress(self, consumed, goal):
        if goal <= 0:
            return 0
        percent = (consumed / goal) * 100
        percent = min(100, percent)
        return percent

    def _calculate_intake(self):
        calories = 0
        protein = 0
        if self.entries:
            for entry in self.entries:
                calories += entry["calories"]
                protein += entry["protein"]
        return {"daily_calories": calories, "daily_protein": protein}

    def _create_summary_card(
            self,
            card,
            name,
            card_color,
            value_color,
            consumed,
            goal,
            unit,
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
            column=0,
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
            column=0,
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
                column=0,
                pady=(16, 8)
            )

    def _render_entries(self, card):
        if not self.entries:
            tk.Label(
                card,
                text="No meals added",
                bg=self.colors["surface"],
                fg=self.colors["muted_text"],
                anchor="w"
            ).pack(
                anchor="w",
                padx=20,
                pady=(0, 20)
            )
        else:
            for entry in self.entries:
                entry_frame=tk.Frame(
                    card,
                    bg=self.colors["surface"],
                )
                entry_frame.pack(
                    fill="x",
                    padx=20,
                    pady=(4,12)
                )
                tk.Label(
                    entry_frame,
                    text=entry["name"],
                    bg=self.colors["surface"],
                    fg=self.colors["text"],
                    anchor="w"
                ).pack(
                    side="left",
                    padx=20,
                    pady=(0,20)
                )
                tk.Label(
                    entry_frame,
                    text=f"{entry['weight']} g | {entry['name']} kcal | {entry['protein']} g protein",
                    bg=self.colors["surface"],
                    fg=self.colors["text"],
                    anchor="w"
                ).pack(
                    side="right",
                    padx=(0, 20),
                    pady=(0, 20)
                )
