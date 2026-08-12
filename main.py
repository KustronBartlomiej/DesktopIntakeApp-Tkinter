import tkinter as tk
from tkinter import ttk
from pages.today_page import TodayPage
from pages.add_meal_page import AddMealPage

class DesktopIntakeApp(tk.Tk):

    def __init__(self):
        super().__init__()
        self.colors={
            "background": "#f9fafb",
            "calories_background": "#ffefde",
            "protein_background": "#d5e7f8", 
            "surface": "#ffffff",
            "text": "#111827",
            "border": "#e5e7eb",
            "navigation_active": "#e5e7eb",
            "navigation_hover": "#f3f4f6",
            "calories": "#f97316",
            "protein": "#005eff",
            "progress_track": "#e5e7eb",
            "muted_text": "#9ca3af",
            "button_primary": "#111827",
            "button_primary_hover": "#374151",
            "button_text": "#ffffff"
        }
        self.fonts={
            "logo": ("Segoe UI", 22, "bold"),
            "page_title": ("Segoe UI", 22, "bold"),
            "navigation": ("Segoe UI", 11),
            "card_title": ("Segoe UI", 12, "bold"),
            "card_value": ("Segoe UI", 18, "bold"),
            "date_font": ("Segoe UI", 10)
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
            font=self.fonts["navigation"],
            anchor="w",
            padding=(12, 10),
            borderwidth=0
        )
        self.style.configure(
            "ActiveNavigation.TButton",
            background=self.colors["navigation_active"],
            foreground=self.colors["text"],
            font=self.fonts["navigation"],
            anchor="w",
            padding=(12, 10),
            borderwidth=0
        )
        self.style.configure(
            "Primary.TButton",
            background=self.colors["button_primary"],
            foreground=self.colors["button_text"],
            font=self.fonts["navigation"],
            padding=(16,10),
            borderwidth=0
        )
        self.style.configure(
            "Form.TEntry",
            background=self.colors["surface"],
            foreground=self.colors["text"],
            padding=(10,8),
            borderwidth=0
        )
        self.style.map(
            "Navigation.TButton",
            background=[("active", self.colors["navigation_hover"]),
                        ("pressed", self.colors["navigation_active"])]
        )
        self.style.map(
            "Primary.TButton",
            background=[("active", self.colors["button_primary_hover"]),
                        ("pressed", self.colors["button_primary"])]
        )
        self.style.configure(
            "Calories.Horizontal.TProgressbar",
            background=self.colors["calories"],
            troughcolor=self.colors["progress_track"],
            borderwidth=0,
            thickness=10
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
        )
        self.navigation_separator.pack(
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

    def _create_page_frame(self):
        frame = tk.Frame(
            master=self.content_frame,
            bg=self.colors["background"]
        )
        frame.pack(
            fill="both",
            expand=True,
            padx=32,
            pady=24
        )

        return frame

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
            font=self.fonts["logo"]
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
        today_page = TodayPage(
            self.content_frame,
            self.colors,
            self.fonts,
            self._show_add_meal
        )
        today_page.pack(
            fill="both",
            expand=True,
            padx=32,
            pady=24
        )
    
    def _show_calendar(self):
        page_frame = self._prepare_page(self.calendar_button)
        self._create_page_title(page_frame, "Calendar")

    def _show_products_list(self):
        page_frame = self._prepare_page(self.product_list_button)
        self._create_page_title(page_frame, "Product Lists")

    def _show_notifications(self):
        page_frame = self._prepare_page(self.notifications_button)
        self._create_page_title(page_frame, "Notifications")

    def _show_settings(self):
        page_frame = self._prepare_page(self.settings_button)
        self._create_page_title(page_frame, "Settings")

    def _logout(self):
        print("Logout")

    def _clear_content(self):
        for child in self.content_frame.winfo_children():
            child.destroy()

    def _set_active_navigation(self, active_button):
        for button in self.navigation_buttons:
            button.configure(style="Navigation.TButton")
        active_button.configure(style="ActiveNavigation.TButton")

    def _create_page_title(self, parent, text):
        tk.Label(
            master=parent,
            text=text,
            bg=self.colors["background"],
            fg=self.colors["text"],
            font=self.fonts["page_title"]
        ).pack(
            anchor="w",
            pady=(0,16)
        )

    def _prepare_page(self, active_button):
        self._clear_content()
        self._set_active_navigation(active_button)
        page_frame = self._create_page_frame()
        return page_frame

    def _show_add_meal(self):
        self._clear_content()
        self._set_active_navigation(self.today_button)
        add_meal_page=AddMealPage(
            self.content_frame, 
            self.colors, 
            self.fonts,
            on_back=self._show_today
        )
        add_meal_page.pack(
            fill="both",
            expand=True,
            padx=32,
            pady=24
        )
        

if __name__ == "__main__":

    app = DesktopIntakeApp()
    app.mainloop()
