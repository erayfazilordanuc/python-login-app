from tkinter import ttk


class HomeScreen(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, padding=24)
        self.controller = controller

        self.title = ttk.Label(self, text="Welcome!", font=("Arial", 18))
        self.title.pack(pady=12)

        self.info = ttk.Label(self, text="Logged in user: (unknown)")
        self.info.pack(pady=6)

        logout = ttk.Button(self, text="Logout", command=self._logout)
        logout.pack(pady=12)

        self.bind("<<ShowEvent>>", self._on_show)

    def _on_show(self, *_):
        user = self.controller.current_user or "(unknown)"
        self.info.config(text=f"Logged in user: {user}")

    def tkraise(self, aboveThis=None):
        super().tkraise(aboveThis)
        # her raise edildiğinde bilgiler güncellensin
        self.event_generate("<<ShowEvent>>")

    def _logout(self):
        self.controller.current_user = None
        self.controller.show("login")
