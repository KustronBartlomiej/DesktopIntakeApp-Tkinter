import tkinter as tk
from tkinter import ttk

class DesktopIntakeApp(tk.Tk):

    def __init__(self):
        super().__init__()
        self.colors={
            "background": "#f9fafb",
            "surface": "#ffffff",
            "text": "#111827",
            "border": "#e5e7eb",
            "navigation_active": "#e5e7eb"
        }
        self._configure_styles()
        self._configure_window()
        self._create_layout()
        self._create_navigation()
        self._show_today()

    def _configure_window(self):
        self.title("Intake App")
        self.geometry("1100x700")
        self.minsize(800, 500)

    def _configure_styles(self):
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.style.configure(
            "Navigation.TButton",
            background=self.colors["surface"],
            foreground=self.colors["text"],
            anchor="w",
            padding=(12, 10),
            borderwidth=0
        )
        self.style.configure(
            "ActiveNavigation.TButton",
            background=self.colors["navigation_active"],
            foreground=self.colors["text"],
            anchor="w",
            padding=(12, 10),
            borderwidth=0
        )

    def _create_layout(self):
        self.main_frame = tk.Frame(self)
        self.main_frame.pack(
            fill="both",
            expand=True
            )
        self.navigation_frame = tk.Frame(
            master=self.main_frame,
            width=220,
            bg=self.colors["surface"])
        self.navigation_frame.pack(
            side="left",
            fill="y"
        )
        self.navigation_separator = ttk.Separator(
            self.main_frame,
            orient="vertical"
        ).pack(
            side="left",
            fill="y"
        )
        self.content_frame = tk.Frame(
            master=self.main_frame,
            bg=self.colors["background"]
        )
        self.content_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.navigation_frame.pack_propagate(False)

    def _create_navigation_button(self, text, command, active=False, side="top"):
        if active:
            style_name = "ActiveNavigation.TButton"
        else:
            style_name = "Navigation.TButton"
        button = ttk.Button(
            master=self.navigation_frame,
            text=text,
            style=style_name,
            command=command
        )
        button.pack(
            fill="x",
            padx=16,
            pady=4,
            side=side
        )

        return button

    def _create_navigation(self):
        self.navigation_buttons = []
        tk.Label(
            self.navigation_frame,
            text="Intake",
            bg=self.colors["surface"],
            fg=self.colors["text"],
            font=("Segoe UI", 22, "bold")
        ).pack(
            anchor="w",
            padx=24,
            pady=(24, 16)
        )
        self.today_button = self._create_navigation_button(
            "Today", 
            self._show_today, 
            True
            )
        self.navigation_buttons.append(self.today_button)

        self.calendar_button = self._create_navigation_button(
            "Calendar",
            self._show_calendar
            )
        self.navigation_buttons.append(self.calendar_button)

        self.product_list_button = self._create_navigation_button(
            "Products Lists",
            self._show_products_list
        )
        self.navigation_buttons.append(self.product_list_button)

        self.notifications_button = self._create_navigation_button(
            "Notifications",
            self._show_notifications
        )
        self.navigation_buttons.append(self.notifications_button)

        self.settings_button = self._create_navigation_button(
            "Settings",
            self._show_settings
        )
        self.navigation_buttons.append(self.settings_button)

        self.logout_button = self._create_navigation_button(
            "Logout",
            self._logout,
            side="bottom"
        )

    def _show_today(self):
        self._clear_content()
        self._set_active_navigation(self.today_button)
        self._create_page_title("Today")
    
    def _show_calendar(self):
        self._clear_content()
        self._set_active_navigation(self.calendar_button)
        self._create_page_title("Calendar")

    def _show_products_list(self):
        self._clear_content()
        self._set_active_navigation(self.product_list_button)
        self._create_page_title("Product Lists")

    def _show_notifications(self):
        self._clear_content()
        self._set_active_navigation(self.notifications_button)
        self._create_page_title("Notifications")

    def _show_settings(self):
        self._clear_content()
        self._set_active_navigation(self.settings_button)
        self._create_page_title("Settings")

    def _logout(self):
        print("Logout")

    def _clear_content(self):
        for child in self.content_frame.winfo_children():
            child.destroy()

    def _set_active_navigation(self, active_button):
        for button in self.navigation_buttons:
            button.configure(style="Navigation.TButton")
        active_button.configure(style="ActiveNavigation.TButton")

    def _create_page_title(self, text):
        tk.Label(
            master=self.content_frame,
            text=text,
            bg=self.colors["background"],
            fg=self.colors["text"],
            font=("Segoe UI", 22, "bold")
        ).pack(
            anchor="nw",
            padx=32,
            pady=(24,16)
        )

if __name__ == "__main__":

    app = DesktopIntakeApp()
    app.mainloop()
