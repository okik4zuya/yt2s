import customtkinter as ctk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from gui.app import App


STEPS = [
    ("download", "1. Download"),
    ("transcribe", "2. Transcribe"),
]


class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, app: "App"):
        super().__init__(parent, width=160, corner_radius=8)
        self.app = app
        self.grid_propagate(False)
        self.buttons: dict[str, ctk.CTkButton] = {}
        self._active = ""
        self._build()

    def _build(self):
        self.grid_rowconfigure(len(STEPS), weight=1)
        for i, (name, label) in enumerate(STEPS):
            btn = ctk.CTkButton(
                self,
                text=label,
                width=144,
                anchor="w",
                command=lambda n=name: self.app.show_panel(n),
            )
            btn.grid(row=i, column=0, padx=8, pady=(8 if i == 0 else 4, 4))
            self.buttons[name] = btn

    def set_active(self, name: str):
        self._active = name
        for n, btn in self.buttons.items():
            if n == name:
                btn.configure(fg_color=("#2563eb", "#1d4ed8"))
            else:
                btn.configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"])

    def update_buttons(self, state):
        # All modules are independent — no step gating
        if self._active:
            self.set_active(self._active)
