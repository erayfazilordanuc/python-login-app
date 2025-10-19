from tkinter import ttk, messagebox


class LoginScreen(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, padding=24)
        self.controller = controller

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=2)
        self.columnconfigure(2, weight=1)

        # for i in range(20):
        #     self.rowconfigure(i, weight=1)

        ttk.Label(self, text="Sign In", font=("Arial", 21)).grid(
            row=0, column=0, columnspan=3, pady=(4, 16), sticky="n")

        ttk.Label(self, text="Username").grid(
            row=1, column=0, sticky="e", padx=3, pady=4)
        self.username = ttk.Entry(self, width=10)
        self.username.grid(row=1, column=1, sticky="ew", padx=6, pady=4)

        ttk.Label(self, text="Password").grid(
            row=2, column=0, sticky="e", padx=3, pady=4)
        self.password = ttk.Entry(
            self, width=10, show="•")
        self.password.grid(row=2, column=1, sticky="ew", padx=6, pady=4)

        ttk.Button(self, text="Sign in", command=self.on_login).grid(
            row=3, column=0, columnspan=3, padx=4, pady=(8,0))

        ttk.Button(self, text="Register", command=self.on_register).grid(
            row=4, column=0, columnspan=3, padx=4, )

    def on_login(self):
        u = self.username.get().strip()
        p = self.password.get()
        if not u or not p:
            messagebox.showwarning("Uyarı", "Kullanıcı adı ve şifre zorunlu.")
            return
        if self.controller.auth_service.authenticate(u, p):
            self.controller.current_user = u
            self.controller.show("home")
        else:
            messagebox.showerror("Hata", "Kullanıcı adı veya şifre hatalı.")

    def on_register(self):
        u = self.username.get().strip()
        p = self.password.get()
        if not u or not p:
            messagebox.showwarning("Uyarı", "Kullanıcı adı ve şifre zorunlu.")
            return
        if self.controller.auth_service.register(u, p):
            self.controller.current_user = u
            self.controller.show("home")
        else:
            messagebox.showerror("Hata", "Kullanıcı adı veya şifre hatalı.")
