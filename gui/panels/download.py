import threading
import customtkinter as ctk
from typing import TYPE_CHECKING
from core.download import download_flow

if TYPE_CHECKING:
    from gui.app import App


class DownloadPanel(ctk.CTkFrame):
    def __init__(self, parent, app: "App"):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self._running = False
        self._build()

    def _build(self):
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self, text="Download", font=ctk.CTkFont(size=18, weight="bold")
        ).grid(row=0, column=0, padx=16, pady=(16, 8), sticky="w")

        ctk.CTkLabel(self, text="YouTube URL").grid(
            row=1, column=0, padx=16, pady=(4, 0), sticky="w"
        )
        self.url_entry = ctk.CTkEntry(
            self, placeholder_text="https://www.youtube.com/watch?v=..."
        )
        self.url_entry.grid(row=2, column=0, padx=16, pady=(2, 8), sticky="ew")

        self.run_btn = ctk.CTkButton(self, text="Download", command=self._run)
        self.run_btn.grid(row=3, column=0, padx=16, pady=8, sticky="w")

    def _run(self):
        if self._running:
            return

        if not self.app.ensure_workspace():
            return

        ws = self.app.ws.workspace
        url = self.url_entry.get().strip()
        if not url:
            self.app.log("[Error] Please enter a YouTube URL.")
            return

        self._running = True
        self.run_btn.configure(state="disabled")
        self.app.log_console.clear()

        def worker():
            try:
                download_flow(ws, url, log=self.app.log)
            finally:
                self._running = False
                self.app.after(0, lambda: self.run_btn.configure(state="normal"))
                self.app.after(0, self.app.refresh_state)

        threading.Thread(target=worker, daemon=True).start()
