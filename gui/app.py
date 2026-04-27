import os
import queue
from dataclasses import dataclass
from tkinter import filedialog

import customtkinter as ctk


@dataclass
class WorkspaceState:
    workspace: str = ""
    has_video_id: bool = False
    has_transcript: bool = False


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("YT2S")
        self.geometry("900x620")
        self.minsize(700, 480)

        self.ws = WorkspaceState()
        self.log_queue: queue.Queue[str] = queue.Queue()

        self._build_layout()
        self._show_panel("download")
        self.after(100, self._poll_queue)

    def _build_layout(self):
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._build_topbar()

        main = ctk.CTkFrame(self, fg_color="transparent")
        main.grid(row=1, column=0, sticky="nsew")
        main.grid_rowconfigure(0, weight=1)
        main.grid_columnconfigure(1, weight=1)

        from gui.sidebar import Sidebar
        self.sidebar = Sidebar(main, app=self)
        self.sidebar.grid(row=0, column=0, sticky="ns", padx=(8, 0), pady=8)

        content = ctk.CTkFrame(main, fg_color="transparent")
        content.grid(row=0, column=1, sticky="nsew", padx=8, pady=8)
        content.grid_rowconfigure(0, weight=1)
        content.grid_rowconfigure(1, weight=0)
        content.grid_columnconfigure(0, weight=1)

        self.panel_frame = ctk.CTkFrame(content)
        self.panel_frame.grid(row=0, column=0, sticky="nsew", pady=(0, 4))
        self.panel_frame.grid_rowconfigure(0, weight=1)
        self.panel_frame.grid_columnconfigure(0, weight=1)

        from gui.log_console import LogConsole
        self.log_console = LogConsole(content, height=200)
        self.log_console.grid(row=1, column=0, sticky="ew")

    def _build_topbar(self):
        bar = ctk.CTkFrame(self, height=48, corner_radius=0)
        bar.grid(row=0, column=0, sticky="ew")
        bar.grid_propagate(False)
        bar.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            bar, text="YT2S", font=ctk.CTkFont(size=16, weight="bold")
        ).grid(row=0, column=0, padx=14, pady=10)

        self.workspace_label = ctk.CTkLabel(bar, text="No workspace selected", anchor="w")
        self.workspace_label.grid(row=0, column=1, padx=8, pady=10, sticky="ew")

        ctk.CTkButton(bar, text="Change", width=80, command=self._pick_workspace).grid(
            row=0, column=2, padx=10, pady=10
        )

    def _pick_workspace(self):
        path = filedialog.askdirectory(title="Select workspace folder")
        if path:
            self.set_workspace(path)

    def ensure_workspace(self) -> bool:
        if self.ws.workspace and os.path.isdir(self.ws.workspace):
            return True
        self.log("[Info] No workspace selected. Please choose a folder.")
        path = filedialog.askdirectory(title="Select workspace folder")
        if path:
            self.set_workspace(path)
            return True
        return False

    def set_workspace(self, path: str):
        self.ws.workspace = path
        self.workspace_label.configure(text=path)
        self.refresh_state()

    def refresh_state(self):
        ws = self.ws.workspace
        if ws and os.path.isdir(ws):
            self.ws.has_video_id = os.path.exists(os.path.join(ws, "video_id.txt"))
            try:
                files = os.listdir(ws)
                self.ws.has_transcript = any(
                    f.startswith("transcript_") and f.endswith(".json") for f in files
                )
            except OSError:
                self.ws.has_transcript = False
        else:
            self.ws.has_video_id = False
            self.ws.has_transcript = False
        self.sidebar.update_buttons(self.ws)  # buttons remain always enabled

    def show_panel(self, name: str):
        self._show_panel(name)

    def _show_panel(self, name: str):
        for w in self.panel_frame.winfo_children():
            w.destroy()

        if name == "download":
            from gui.panels.download import DownloadPanel
            panel = DownloadPanel(self.panel_frame, app=self)
        elif name == "transcribe":
            from gui.panels.transcribe import TranscribePanel
            panel = TranscribePanel(self.panel_frame, app=self)
        else:
            return

        panel.grid(row=0, column=0, sticky="nsew")
        self.sidebar.set_active(name)

    def log(self, text: str):
        self.log_queue.put(text)

    def _poll_queue(self):
        try:
            while True:
                text = self.log_queue.get_nowait()
                self.log_console.write(text)
        except queue.Empty:
            pass
        self.after(100, self._poll_queue)
