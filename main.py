import sys
import os


def main():
    workspace = sys.argv[1] if len(sys.argv) > 1 else None

    if workspace and not os.path.isdir(workspace):
        print(f"Invalid workspace path: {workspace}")
        sys.exit(1)

    import customtkinter as ctk
    from gui.app import App

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = App()
    if workspace:
        app.set_workspace(workspace)
    app.mainloop()


if __name__ == "__main__":
    main()
