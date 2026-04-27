import threading
import customtkinter as ctk
from typing import TYPE_CHECKING
from modules.transcribe import LANGUAGE_OPTIONS, extract_video_id
from core.research import research_flow, research_flow_ids

if TYPE_CHECKING:
    from gui.app import App


class TranscribePanel(ctk.CTkFrame):
    def __init__(self, parent, app: "App"):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self._running = False
        self._build()

    def _build(self):
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self, text="Transcribe", font=ctk.CTkFont(size=18, weight="bold")
        ).grid(row=0, column=0, padx=16, pady=(16, 8), sticky="w")

        ctk.CTkLabel(
            self,
            text="YouTube URLs or Video IDs  (one per line, leave empty to use workspace video_id.txt)",
            font=ctk.CTkFont(size=12),
        ).grid(row=1, column=0, padx=16, pady=(4, 0), sticky="w")

        self.urls_box = ctk.CTkTextbox(self, height=120, wrap="none")
        self.urls_box.grid(row=2, column=0, padx=16, pady=(4, 8), sticky="ew")

        ctk.CTkLabel(self, text="Language").grid(
            row=3, column=0, padx=16, pady=(4, 0), sticky="w"
        )

        lang_names = list(LANGUAGE_OPTIONS.keys())
        self.lang_combo = ctk.CTkComboBox(self, values=lang_names, state="readonly", width=200)
        self.lang_combo.set(lang_names[0])
        self.lang_combo.grid(row=4, column=0, padx=16, pady=(2, 8), sticky="w")

        self.run_btn = ctk.CTkButton(self, text="Transcribe", command=self._run)
        self.run_btn.grid(row=5, column=0, padx=16, pady=8, sticky="w")

    def _run(self):
        if self._running:
            return

        if not self.app.ensure_workspace():
            return

        ws = self.app.ws.workspace
        lang_name = self.lang_combo.get()
        language_code = LANGUAGE_OPTIONS[lang_name]

        raw_text = self.urls_box.get("1.0", "end").strip()
        lines = [ln.strip() for ln in raw_text.splitlines() if ln.strip()]

        if lines:
            video_ids = []
            bad = []
            for line in lines:
                vid = extract_video_id(line)
                if vid:
                    video_ids.append(vid)
                else:
                    bad.append(line)
            if bad:
                for b in bad:
                    self.app.log(f"[Transcribe] Could not parse video ID: {b}")
            if not video_ids:
                self.app.log("[Transcribe] No valid video IDs found.")
                return
        else:
            video_ids = None  # will fall back to video_id.txt

        self._running = True
        self.run_btn.configure(state="disabled")
        self.app.log_console.clear()

        def worker():
            try:
                if video_ids:
                    research_flow_ids(ws, video_ids, language_code=language_code, log=self.app.log)
                else:
                    research_flow(ws, language_code=language_code, log=self.app.log)
            finally:
                self._running = False
                self.app.after(0, lambda: self.run_btn.configure(state="normal"))
                self.app.after(0, self.app.refresh_state)

        threading.Thread(target=worker, daemon=True).start()
