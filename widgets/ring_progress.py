import tkinter as tk

class RingProgress(tk.Canvas):

    def __init__(self, parent, background, track_color, progress_color, text_color, value=0, size=100):
        super().__init__(
            master = parent,
            width=size,
            height=size,
            bg=background,
            highlightthickness=0
        )
        self.track_color=track_color
        self.size=size
        self.progress_color=progress_color
        self.value=value
        self.text_color=text_color
        self._draw_widget()
        self._draw_arc()
        self._draw_percent()

    def _draw_widget(self):
        self.create_oval(
            16,
            16,
            self.size-16, 
            self.size-16,
            outline=self.track_color,
            width=12
        )

    def _draw_arc(self):
        self.value = max(0, min(self.value, 100))
        self.create_arc(
            16,
            16,
            self.size-16,
            self.size-16,
            start=90,
            extent=-(360 * self.value / 100),
            style="arc",
            outline=self.progress_color,
            width=12
        )

    def _draw_percent(self):
        self.create_text(
            self.size/2,
            self.size/2,
            fill=self.text_color,
            font=("Segoe UI", 18, "bold"),
            text=f"{round(self.value)}%"
        )