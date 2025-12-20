import tkinter as tk
from tkinter import ttk, messagebox
import import_sqlite
from services.user_service import UserService
from services.police_service import PoliceService
from services.intervention_service import InterventionService
from services.badge_service import BadgeService
from models.intervencion import Intervencion
from models.marbete import MarbetePolicial

# Fix for High DPI displays on Windows
try:
    from ctypes import windll
    windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

class MobileApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # Configuración de la ventana (estilo móvil)
        self.title("Sistema Intervenciones")
        # Tamaño inicial más un mínimo, y permitir redimensionar para mejor respuesta
        self.geometry("420x720")
        self.minsize(360, 500)
        self.resizable(True, True)
        self.configure(bg="#f0f2f5")
        # Hacer que el contenido principal crezca con la ventana
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Inicializar base de datos
        try:
            import_sqlite.inicializar_bd()
        except Exception:
            pass

        # Estado de la sesión
        self.usuario_logueado = None

        # Contenedor principal para las "pantallas"
        self.container = tk.Frame(self, bg="#f0f2f5")
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Estilos
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure('TFrame', background='#f0f2f5')
        self.style.configure('TLabel', background='#f0f2f5', font=('Helvetica', 12))
        self.style.configure('Header.TLabel', background='#1877f2', foreground='white', font=('Helvetica', 16, 'bold'), padding=10)
        self.style.configure('TButton', font=('Helvetica', 12), padding=10)
        self.style.configure('Card.TFrame', background='white', relief='raised', borderwidth=1)

        # Inicializar pantallas
        for F in (LoginScreen, HomeScreen, SearchPoliceScreen, AddInterventionScreen, MyInterventionsScreen, ReportBadgeScreen):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("LoginScreen")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()
        # Si la pantalla tiene un método 'on_show', lo llamamos (útil para refrescar datos)
        if hasattr(frame, "on_show"):
            frame.on_show()

    def set_user(self, user):
        self.usuario_logueado = user


class BaseScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f0f2f5")
        self.controller = controller

    def create_header(self, title, show_back=False):
        header_frame = tk.Frame(self, bg="#1877f2", height=60)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        if show_back:
            btn_back = tk.Button(header_frame, text="<", font=('Segoe UI', 14, 'bold'),
                                 bg="#1877f2", fg="white", bd=0, activebackground="#166fe5",
                                 cursor="hand2",
                                 command=lambda: self.controller.show_frame("HomeScreen"))
            btn_back.pack(side="left", padx=10)

        lbl_title = tk.Label(header_frame, text=title, font=('Segoe UI', 16, 'bold'),
                             bg="#1877f2", fg="white")
        lbl_title.pack(side="left", padx=10, pady=15)


class LoginScreen(BaseScreen):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        # Layout responsivo con grid: centramos verticalmente
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        center_frame = tk.Frame(self, bg="#f0f2f5")
        center_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        center_frame.grid_rowconfigure(0, weight=1)
        center_frame.grid_rowconfigure(2, weight=1)
        center_frame.grid_columnconfigure(0, weight=1)
        inner = tk.Frame(center_frame, bg="#f0f2f5")
        inner.grid(row=1, column=0, sticky="n", padx=10)

        lbl_logo = tk.Label(inner, text="👮", font=('Segoe UI', 64), bg="#f0f2f5")
        lbl_logo.pack(pady=20)

        lbl_title = tk.Label(inner, text="Sistema Policial", font=('Segoe UI', 20, 'bold'), bg="#f0f2f5", fg="#333")
        lbl_title.pack(pady=10)

        btn_login = tk.Button(inner, text="Ingresar como Ciudadano",
                              font=('Segoe UI', 14), bg="#1877f2", fg="white",
                              activebackground="#166fe5", activeforeground="white",
                              relief="flat", width=20, cursor="hand2",
                              command=self.login)
        btn_login.pack(pady=20)

    def login(self):
        # Simular login con el usuario por defecto del main.py
        dni_logueado = "87654321"
        user = UserService.get_user_by_dni(dni_logueado)
        
        if not user:
            user = UserService.create_user(
                "Hebert", "Villafuerte C", dni_logueado, "hebert.villafuerte@email.com", "Distrito Central"
            )
        
        self.controller.set_user(user)
        self.controller.show_frame("HomeScreen")


class HomeScreen(BaseScreen):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.create_header("Inicio")
        
        self.content = tk.Frame(self, bg="#f0f2f5")
        self.content.pack(fill="both", expand=True, padx=20, pady=20)

        self.lbl_welcome = tk.Label(self.content, text="", font=('Segoe UI', 14), bg="#f0f2f5", fg="#333")
        self.lbl_welcome.pack(pady=20, anchor="w", padx=10)

        self.create_menu_button("Validar Policía", "SearchPoliceScreen", "#4CAF50")
        self.create_menu_button("Mis Intervenciones", None, "#FF9800", command=self.show_my_interventions)
        self.create_menu_button("Reportar sin CIP (marbete)", "ReportBadgeScreen", "#9C27B0")
        
    def create_menu_button(self, text, target_screen, color, command=None):
        cmd = command if command else lambda: self.controller.show_frame(target_screen)
        
        # Frame contenedor para el botón para darle padding externo
        btn_container = tk.Frame(self.content, bg="#f0f2f5")
        btn_container.pack(fill="x", pady=10)
        
        btn = tk.Button(btn_container, text=text, font=('Segoe UI', 12, 'bold'),
                        bg=color, fg="white", activebackground=color, relief="flat",
                        cursor="hand2",
                        height=2, command=cmd)
        # Usamos place dentro del contenedor para evitar que se desborde si el DPI es muy alto
        # Centramos el botón y le damos un ancho del 90%
        btn.place(relx=0.5, rely=0.5, relwidth=0.9, relheight=1.0, anchor="center")
        
        # Ajustamos la altura del contenedor para que el botón quepa (height=2 en Button es aprox 50-60px)
        btn_container.config(height=60)
        btn_container.pack_propagate(False) # Evita que el frame se encoja

    def on_show(self):
        user = self.controller.usuario_logueado
        if user:
            self.lbl_welcome.config(text=f"Hola, {user._nombre}")

    def show_my_interventions(self):
        self.controller.show_frame("MyInterventionsScreen")


class MyInterventionsScreen(BaseScreen):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.create_header("Mis intervenciones", show_back=True)

        self.content = tk.Frame(self, bg="#f0f2f5")
        self.content.pack(fill="both", expand=True, padx=10, pady=10)

        self.listbox = tk.Listbox(self.content, font=("Segoe UI", 11))
        self.listbox.pack(fill="both", expand=True, side="left")

        scrollbar = tk.Scrollbar(self.content, orient="vertical", command=self.listbox.yview)
        scrollbar.pack(fill="y", side="right")
        self.listbox.config(yscrollcommand=scrollbar.set)

        self.label_empty = tk.Label(self.content, text="No tienes intervenciones registradas.",
                                    bg="#f0f2f5", fg="#555", font=("Segoe UI", 11))
        self.label_empty.pack(pady=20)

    def on_show(self):
        self.listbox.delete(0, tk.END)
        user = self.controller.usuario_logueado
        if not user:
            return

        interventions = InterventionService.get_interventions_by_citizen(user._dni)

        if not interventions:
            self.label_empty.pack(pady=20)
            return

        self.label_empty.forget()

        for intervencion in interventions:
            texto = f"{intervencion.get_id_policia()} | {intervencion.get_puntuacion()}/5 | {intervencion.get_descripcion()}"
            self.listbox.insert(tk.END, texto)


class SearchPoliceScreen(BaseScreen):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.create_header("Buscar Policía", show_back=True)

        self.content = tk.Frame(self, bg="#f0f2f5")
        self.content.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(self.content, text="Ingrese CIP del Policía:", bg="#f0f2f5").pack(anchor="w")
        
        self.entry_cip = tk.Entry(self.content, font=('Helvetica', 14))
        self.entry_cip.pack(fill="x", pady=5)

        btn_search = tk.Button(self.content, text="Buscar", bg="#1877f2", fg="white",
                               font=('Helvetica', 12), relief="flat",
                               command=self.search_police)
        btn_search.pack(fill="x", pady=10)

        self.result_frame = tk.Frame(self.content, bg="white", bd=1, relief="solid")
        self.result_frame.pack(fill="x", pady=20)
        self.result_frame.pack_forget()

        self.lbl_name = tk.Label(self.result_frame, text="", font=('Helvetica', 12, 'bold'), bg="white")
        self.lbl_name.pack(pady=5)
        
        self.lbl_details = tk.Label(self.result_frame, text="", font=('Helvetica', 10), bg="white")
        self.lbl_details.pack(pady=5)

        self.btn_intervene = tk.Button(self.result_frame, text="Registrar Intervención", 
                                       bg="#E91E63", fg="white", font=('Helvetica', 11), relief="flat",
                                       command=self.go_to_intervention)
        self.btn_intervene.pack(pady=10, fill="x", padx=10)

        self.stats_frame = tk.Frame(self.content, bg="white", bd=1, relief="solid")
        self.stats_frame.pack(fill="x", pady=(0, 10))
        self.stats_frame.pack_forget()

        self.lbl_rating = tk.Label(self.stats_frame, text="", font=('Helvetica', 11, 'bold'), bg="white")
        self.lbl_rating.pack(pady=(8, 4), padx=10, anchor="w")

        self.lbl_stats = tk.Label(self.stats_frame, text="", font=('Helvetica', 10), bg="white", fg="#555")
        self.lbl_stats.pack(pady=(0, 8), padx=10, anchor="w")

        self.current_police = None

    def search_police(self):
        cip = self.entry_cip.get().strip().upper()
        if not cip:
            return

        police = PoliceService.get_police_by_cip(cip)
        if police:
            self.current_police = police
            self.lbl_name.config(text=police.get_nombre_completo())
            self.lbl_details.config(text=f"Rango: {police.get_rango()}\nUnidad: {police.get_unidad()}")
            self.result_frame.pack(fill="x", pady=20)

            stats = police.obtener_estadisticas()
            if stats["total_intervenciones"] > 0:
                self.lbl_rating.config(text=f"Calificación promedio: {stats['valoracion_promedio']}/5")
                self.lbl_stats.config(
                    text=f"Intervenciones: {stats['total_intervenciones']}  Buenas (4-5): {stats['intervenciones_buenas']}  Malas (1-2): {stats['intervenciones_malas']}"
                )
            else:
                self.lbl_rating.config(text="Sin calificaciones todavía")
                self.lbl_stats.config(text="Este policía aún no tiene intervenciones registradas.")

            self.stats_frame.pack(fill="x", pady=(0, 10))
        else:
            self.current_police = None
            self.result_frame.pack_forget()
            self.stats_frame.pack_forget()
            messagebox.showerror("Error", "Policía no encontrado")

    def go_to_intervention(self):
        if self.current_police:
            # Pass police to next screen
            add_screen = self.controller.frames["AddInterventionScreen"]
            add_screen.set_police(self.current_police)
            self.controller.show_frame("AddInterventionScreen")


class ReportBadgeScreen(BaseScreen):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.create_header("Reportar por marbete", show_back=True)

        self.content = tk.Frame(self, bg="#f0f2f5")
        self.content.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(self.content, text="Marbete del policía:", bg="#f0f2f5").pack(anchor="w")
        self.entry_badge = tk.Entry(self.content, font=("Helvetica", 14))
        self.entry_badge.pack(fill="x", pady=5)

        tk.Label(self.content, text="Descripción:", bg="#f0f2f5").pack(anchor="w")
        self.txt_desc = tk.Text(self.content, height=4, font=("Helvetica", 11))
        self.txt_desc.pack(fill="x", pady=5)

        tk.Label(self.content, text="Puntuación (1-5):", bg="#f0f2f5").pack(anchor="w")
        self.scale_score = tk.Scale(self.content, from_=1, to=5, orient="horizontal", bg="#f0f2f5", highlightthickness=0)
        self.scale_score.set(3)
        self.scale_score.pack(fill="x", pady=5)

        btn_submit = tk.Button(self.content, text="Guardar reporte", bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"), relief="flat", command=self.submit)
        btn_submit.pack(fill="x", pady=10)

        self.summary_label = tk.Label(self.content, text="", bg="#f0f2f5", fg="#333", font=("Segoe UI", 11, "bold"))
        self.summary_label.pack(anchor="w", pady=(10, 5))

        self.listbox = tk.Listbox(self.content, font=("Segoe UI", 10))
        self.listbox.pack(fill="both", expand=True, side="left")

        scrollbar = tk.Scrollbar(self.content, orient="vertical", command=self.listbox.yview)
        scrollbar.pack(fill="y", side="right")
        self.listbox.config(yscrollcommand=scrollbar.set)

    def submit(self):
        badge = self.entry_badge.get().strip().upper()
        if not badge:
            messagebox.showwarning("Faltan datos", "Ingrese el marbete del policía.")
            return

        desc = self.txt_desc.get("1.0", tk.END).strip()
        if not desc:
            messagebox.showwarning("Faltan datos", "Ingrese una descripción.")
            return

        score = self.scale_score.get()
        user = self.controller.usuario_logueado
        if not user:
            messagebox.showerror("Error", "No hay usuario logueado.")
            return

        try:
            BadgeService.report_badge(badge, user._dni, desc, score)
            messagebox.showinfo("Éxito", "Reporte registrado para este marbete.")
            self.txt_desc.delete("1.0", tk.END)
            self.scale_score.set(3)
            self.load_reports(badge)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo registrar el reporte: {e}")

    def load_reports(self, badge):
        marbete = MarbetePolicial(badge)
        rows = marbete.get_reportes()

        self.listbox.delete(0, tk.END)
        if not rows:
            self.summary_label.config(text="Sin reportes para este marbete.")
            return

        total = len(rows)
        promedio = round(sum(row["puntuacion"] for row in rows) / total, 2)
        self.summary_label.config(text=f"Reportes: {total}  Promedio: {promedio}/5")

        for row in rows:
            nombre = f'{row["nombre"]} {row["apellido"]}'
            texto = f'{row["puntuacion"]}/5 - {nombre}: {row["description"]}'
            self.listbox.insert(tk.END, texto)

class AddInterventionScreen(BaseScreen):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.create_header("Nueva Intervención", show_back=True)
        
        self.police = None

        self.content = tk.Frame(self, bg="#f0f2f5")
        self.content.pack(fill="both", expand=True, padx=20, pady=20)

        self.lbl_target = tk.Label(self.content, text="Afectado: ...", font=('Helvetica', 11, 'bold'), bg="#f0f2f5")
        self.lbl_target.pack(anchor="w", pady=10)

        tk.Label(self.content, text="Descripción:", bg="#f0f2f5").pack(anchor="w")
        self.txt_desc = tk.Text(self.content, height=5, font=('Helvetica', 11))
        self.txt_desc.pack(fill="x", pady=5)

        tk.Label(self.content, text="Puntuación (1-5):", bg="#f0f2f5").pack(anchor="w")
        self.scale_score = tk.Scale(self.content, from_=1, to=5, orient="horizontal", bg="#f0f2f5", highlightthickness=0)
        self.scale_score.set(3)
        self.scale_score.pack(fill="x", pady=5)

        btn_submit = tk.Button(self.content, text="Enviar Reporte", bg="#4CAF50", fg="white",
                               font=('Helvetica', 14, 'bold'), relief="flat",
                               command=self.submit)
        btn_submit.pack(fill="x", pady=20)

    def set_police(self, police):
        self.police = police
        self.lbl_target.config(text=f"Policía: {police.get_nombre_completo()}")
        self.txt_desc.delete("1.0", tk.END)
        self.scale_score.set(3)

    def submit(self):
        if not self.police:
            return

        desc = self.txt_desc.get("1.0", tk.END).strip()
        if not desc:
            messagebox.showwarning("Faltan datos", "Por favor ingrese una descripción.")
            return

        score = self.scale_score.get()
        user = self.controller.usuario_logueado

        intervencion = Intervencion(
            self.police.get_id_policia(),
            user,
            desc,
            score
        )

        try:
            self.police.agregar_intervencion(intervencion)
            messagebox.showinfo("Éxito", "Intervención registrada correctamente.")
            self.controller.show_frame("HomeScreen")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo registrar: {e}")

if __name__ == "__main__":
    app = MobileApp()
    app.mainloop()
