from tkinter import *
import math
from pathlib import Path


class App(Tk):
    def __init__(self, auth_service, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("Login Page")
        self._set_icon()
        w = 500
        h = 250
        self.geometry(f"{w}x{h}")
        self.minsize(w, h)
        self.configure(bg="#f5f7fb")

        self.auth_service = auth_service
        self.current_user: str | None = None

        container = Frame(self)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self._frames = {}
        self._container = container

        self.after(0, self._post_init_ui)

    def _set_icon(self):
        p = Path(__file__).resolve().parents[1] / "resources" / "icon.png"
        if p.exists():
            try:
                img = PhotoImage(file=str(p))
                self.iconphoto(False, img)
                self._icon_img = img
            except Exception:
                pass

    def _post_init_ui(self):
        self._center_on_screen()
        self._bring_to_front()

    def _center_on_screen(self):
        self.update_idletasks()
        w = self.winfo_width()
        h = self.winfo_height()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - math.ceil(h*(1.25))) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _center_near_pointer(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        px, py = self.winfo_pointerx(), self.winfo_pointery()
        x = max(0, px - w // 2)
        y = max(0, py - h // 2)
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _bring_to_front(self):
        self.update_idletasks()
        self.lift()
        self.attributes("-topmost", True)
        self.after(10, lambda: self.attributes("-topmost", False))
        try:
            self.focus_force()
        except TclError:
            pass

    def register_screen(self, name: str, frame_cls):
        frame = frame_cls(parent=self._container, controller=self)
        self._frames[name] = frame
        frame.grid(row=0, column=0, sticky="nsew")

    def show(self, name: str):
        self._frames[name].tkraise()
