import tkinter as tk

class RingProgress(tk.Canvas):

    def __init__(self, parent, background, track_color, progress_color, value=0, size=100):
        super().__init__(
            master = parent,
            width=size,
            height=size,
            bg=background,
            highlightthickness=0
        )
        self.track_color=track_color
        self.size=size
        self._draw_widget()
        self.progress_color=progress_color
        self.value=value
        self._draw_arc()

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