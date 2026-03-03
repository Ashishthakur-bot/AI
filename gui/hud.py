import customtkinter as ctk

def start_hud():
    ctk.set_appearance_mode("dark")

    app = ctk.CTk()
    app.geometry("400x300")
    app.title("NOVA HUD")

    label = ctk.CTkLabel(app, text="NOVA ONLINE")
    label.pack(pady=20)

    return app