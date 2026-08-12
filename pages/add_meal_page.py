import tkinter as tk
from tkinter import ttk
from datetime import date

class AddMealPage(tk.Frame):

    def __init__(self, parent, colors, fonts, on_back):
        super().__init__(parent, bg=colors["surface"])
        self.parent=parent
        self.colors=colors
        self.fonts=fonts
        self.on_back=on_back
        self.name_var=tk.StringVar()
        self.kcal_var=tk.StringVar()
        self.protein_var=tk.StringVar()
        self.date_var=tk.StringVar(value=date.today().isoformat())
        self._build_ui()

    def _build_ui(self):
        meal_frame=tk.Frame(
            self,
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
        fields={
                "Meal name": self.name_var,
                "Calories / 100g": self.kcal_var,
                "Protein / 100g": self.protein_var,
                "Date": self.date_var
            }
        form_frame=tk.Frame(
            meal_frame,
            background=self.colors["surface"]
        )
        form_frame.pack(
            fill="x",
            pady=(0,16)
        )
        for row, items in enumerate(fields.items()):
            self._create_form_line(form_frame, items[0], items[1], row)
        form_frame.columnconfigure(1, weight=1)
        buttons_frame=tk.Frame(
            meal_frame,
            background=self.colors["surface"]
        )
        buttons_frame.pack(
            fill="x",
            pady=(0,16)
        )
        button_back=ttk.Button(
            buttons_frame,
            text="Back",
            command=self.on_back,
            style="Primary.TButton"
        )
        button_back.pack(
            anchor="s",
            pady=(2,0),
            side="left"
        )
        button_next=ttk.Button(
            buttons_frame,
            text="Next",
            command=self.on_next,
            style="Primary.TButton"
        )
        button_next.pack(
            anchor="s",
            pady=(2,0),
            side="right"
        )

    def _create_form_line(self, parent, line_title, var, row):
        label = tk.Label(
            parent,
            text=line_title,
            bg=self.colors["surface"],
            fg=self.colors["text"]
        )
        label.grid(
            row=row,
            column=0,
            padx=(0,16),
            pady=8,
            sticky="w"
        )
        entry=ttk.Entry(
            parent,
            width=20,
            textvariable=var,
            style="Frame.TEntry"
        )
        entry.grid(
            row=row,
            column=1,
            sticky="ew",
            pady=8
        )

    def on_next(self):
        ...