# /// script
# requires-python = "==3.14.7"
# dependencies = ["customtkinter==5.2.2"]
# ///
"""Presentación local del TFM."""

import backend


def create_window():
    import customtkinter as ctk

    window = ctk.CTk()
    window.title("TFM · Sentimiento financiero")
    window.geometry("780x460")
    window.minsize(660, 400)
    window.grid_columnconfigure(1, weight=1)
    window.grid_rowconfigure(0, weight=1)

    sidebar = ctk.CTkFrame(window, corner_radius=0)
    sidebar.grid(row=0, column=0, sticky="nsew")
    ctk.CTkLabel(sidebar, text="TFM", font=ctk.CTkFont(size=24, weight="bold")).pack(
        anchor="w", padx=20, pady=(24, 16),
    )
    ctk.CTkLabel(sidebar, text="Entorno").pack(anchor="w", padx=20)
    for stage in ("Fuente", "Auditoría", "Tratamientos", "Base", "Medición", "Panel y análisis", "Resultados"):
        ctk.CTkButton(sidebar, text=stage, state="disabled").pack(padx=20, pady=3)

    panel = ctk.CTkFrame(window, fg_color="transparent")
    panel.grid(row=0, column=1, sticky="nsew", padx=24, pady=24)
    ctk.CTkLabel(panel, text="Entorno de ejecución", font=ctk.CTkFont(size=24, weight="bold")).pack(anchor="w")
    ctk.CTkLabel(panel, text="Etapas de investigación pendientes de implementación.").pack(anchor="w", pady=(4, 16))
    details = ctk.CTkTextbox(panel, wrap="word")
    details.pack(fill="both", expand=True)
    for key, value in backend.environment().items():
        details.insert("end", f"{key.replace('_', ' ').capitalize()}\n{value}\n\n")
    details.configure(state="disabled")
    return window


if __name__ == "__main__":
    create_window().mainloop()
