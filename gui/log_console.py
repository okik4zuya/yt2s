import customtkinter as ctk


class LogConsole(ctk.CTkFrame):
    def __init__(self, parent, height=180):
        super().__init__(parent, height=height)
        self.grid_propagate(False)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.textbox = ctk.CTkTextbox(self, state="disabled", wrap="word")
        self.textbox.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

    def write(self, text: str):
        self.textbox.configure(state="normal")
        self.textbox.insert("end", text + "\n")
        self.textbox.see("end")
        self.textbox.configure(state="disabled")

    def clear(self):
        self.textbox.configure(state="normal")
        self.textbox.delete("1.0", "end")
        self.textbox.configure(state="disabled")
