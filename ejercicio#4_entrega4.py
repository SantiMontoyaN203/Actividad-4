import tkinter as tk
from tkinter import ttk, messagebox
import re

class EquipoLlenoError(Exception):
    pass
class DatoNumericoError(Exception):
    pass
class LongitudExcedidaError(Exception):
    pass
class ContrasenaInvalidaError(Exception):
    pass
class ContrasenasMisMatchError(Exception):
    pass

class Programador:
    def __init__(self, nombre: str, apellidos: str):
        self.nombre   = nombre
        self.apellidos = apellidos
    def __str__(self):
        return f"{self.nombre} {self.apellidos}"

class EquipoMaratonProgramacion:
    MIN_PROG = 2
    MAX_PROG = 3
    def __init__(self, nombre: str, universidad: str, lenguaje: str, tamano: int):
        self.nombre      = nombre
        self.universidad = universidad
        self.lenguaje    = lenguaje
        self.tamano      = tamano
        self._programadores: list[Programador] = []
    def esta_completo(self) -> bool:
        return len(self._programadores) >= self.MAX_PROG
    def agregar_programador(self, nombre: str, apellidos: str) -> None:
        if self.esta_completo():
            raise EquipoLlenoError(
                f"El equipo '{self.nombre}' ya tiene {self.MAX_PROG} "
                "programadores y no puede recibir más.")
        self._programadores.append(Programador(nombre, apellidos))
    @staticmethod
    def validar_nombre_apellido(valor: str, campo: str = "Campo") -> None:
        if any(ch.isdigit() for ch in valor):
            raise DatoNumericoError(
                f"'{campo}' no puede contener números. Valor: '{valor}'")
        if len(valor) >= 20:
            raise LongitudExcedidaError(
                f"'{campo}' no puede tener 20 o más caracteres (actual: {len(valor)}).")
    def get_programadores(self) -> list[Programador]:
        return list(self._programadores)
    def resumen(self) -> str:
        return (
            f"Nombre: {self.nombre}  |  Universidad: {self.universidad}  |  "
            f"Lenguaje: {self.lenguaje}  |  Tamaño: {self.tamano}")

def validar_contrasena(pwd: str, confirmacion: str) -> None:
    errores = []
    if len(pwd) < 8:
        errores.append("Debe tener al menos 8 caracteres.")
    if " " in pwd:
        errores.append("No puede contener espacios en blanco.")
    if not re.search(r"[a-z]", pwd):
        errores.append("Debe contener al menos una minúscula.")
    if not re.search(r"[A-Z]", pwd):
        errores.append("Debe contener al menos una mayúscula.")
    if not re.search(r"\d", pwd):
        errores.append("Debe contener al menos un número.")
    if not re.search(r"[^a-zA-Z0-9\s]", pwd):
        errores.append("Debe contener al menos un carácter especial (!@#$%...).")
    if errores:
        raise ContrasenaInvalidaError("Contraseña inválida:\n - " + "\n - ".join(errores))
    if pwd != confirmacion:
        raise ContrasenasMisMatchError("Las contraseñas ingresadas no coinciden.")

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Maratón de Programación – Actividad 4")
        self.geometry("620x530")
        self.configure(bg="#f0f0f0")
        self.resizable(False, False)
        self.equipo: EquipoMaratonProgramacion | None = None
        style = ttk.Style(self)
        style.theme_use("clam")
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        self._tab_equipo()
        self._tab_programadores()
        self._tab_contrasena()
        frame_log = tk.LabelFrame(
            self, text=" Monitor de Ejecución y Excepciones ",
            bg="#f0f0f0", fg="#333", font=("Arial", 10, "bold"))
        frame_log.pack(fill="both", padx=10, pady=5, side="bottom")
        self.text_log = tk.Text(
            frame_log, height=5, wrap="word",
            font=("Consolas", 10), bg="#222", fg="#fff")
        self.text_log.pack(fill="both", expand=True, padx=5, pady=5)
        self.text_log.tag_config("exito", foreground="#4af626")
        self.text_log.tag_config("error", foreground="#ff5555")
        self.text_log.config(state="disabled")
    def log(self, mensaje: str, es_error: bool = False):
        self.text_log.config(state="normal")
        tag    = "error" if es_error else "exito"
        prefijo = "[❌ ERROR] " if es_error else "[✔ ÉXITO] "
        self.text_log.insert("end", f"{prefijo}{mensaje}\n", tag)
        self.text_log.see("end")
        self.text_log.config(state="disabled")
    def _tab_equipo(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  Datos del Equipo  ")
        lf = ttk.LabelFrame(tab, text=" Información del Equipo ")
        lf.pack(fill="x", padx=10, pady=10)
        ttk.Label(lf, text="Nombre del equipo:").grid(row=0, column=0, padx=8, pady=6, sticky="w")
        self.e_nombre = ttk.Entry(lf, width=30)
        self.e_nombre.grid(row=0, column=1, padx=8, pady=6)
        ttk.Label(lf, text="Universidad:").grid(row=1, column=0, padx=8, pady=6, sticky="w")
        self.e_universidad = ttk.Entry(lf, width=30)
        self.e_universidad.grid(row=1, column=1, padx=8, pady=6)
        ttk.Label(lf, text="Lenguaje de programación:").grid(row=2, column=0, padx=8, pady=6, sticky="w")
        self.e_lenguaje = ttk.Entry(lf, width=30)
        self.e_lenguaje.grid(row=2, column=1, padx=8, pady=6)
        ttk.Label(lf, text="Tamaño del equipo (2–3):").grid(row=3, column=0, padx=8, pady=6, sticky="w")
        self.e_tamano = ttk.Entry(lf, width=10)
        self.e_tamano.grid(row=3, column=1, padx=8, pady=6, sticky="w")
        ttk.Button(lf, text="Crear Equipo", command=self._crear_equipo).grid(
            row=4, column=0, columnspan=2, pady=12)
        lf2 = ttk.LabelFrame(tab, text=" Equipo Creado ")
        lf2.pack(fill="x", padx=10, pady=5)
        self.lbl_resumen = ttk.Label(lf2, text="(ningún equipo creado aún)", foreground="gray")
        self.lbl_resumen.pack(padx=8, pady=8, anchor="w")
    def _tab_programadores(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  Programadores  ")
        lf = ttk.LabelFrame(tab, text=" Agregar Programador al Equipo ")
        lf.pack(fill="x", padx=10, pady=10)
        ttk.Label(lf, text="Nombre:").grid(row=0, column=0, padx=8, pady=6, sticky="w")
        self.e_prog_nombre = ttk.Entry(lf, width=25)
        self.e_prog_nombre.grid(row=0, column=1, padx=8, pady=6)
        ttk.Label(lf, text="Apellidos:").grid(row=1, column=0, padx=8, pady=6, sticky="w")
        self.e_prog_apellidos = ttk.Entry(lf, width=25)
        self.e_prog_apellidos.grid(row=1, column=1, padx=8, pady=6)
        ttk.Button(lf, text="Agregar Programador", command=self._agregar_programador).grid(
            row=2, column=0, columnspan=2, pady=12)
        lf2 = ttk.LabelFrame(tab, text=" Programadores del Equipo ")
        lf2.pack(fill="both", expand=True, padx=10, pady=5)
        self.lbl_equipo_prog = ttk.Label(lf2, text="Equipo: (ninguno)", foreground="gray")
        self.lbl_equipo_prog.pack(anchor="w", padx=8, pady=(6, 2))
        self.lista_progs = tk.Listbox(
            lf2, font=("Consolas", 10), height=6,
            bg="#ffffff", selectbackground="#4a90d9")
        self.lista_progs.pack(fill="both", expand=True, padx=8, pady=6)
        self.lbl_conteo = ttk.Label(lf2, text="0 / 3 programadores", foreground="gray")
        self.lbl_conteo.pack(anchor="e", padx=8, pady=(0, 6))
    def _tab_contrasena(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="  Contraseña  ")
        lf_req = ttk.LabelFrame(tab, text=" Requisitos de la Contraseña ")
        lf_req.pack(fill="x", padx=10, pady=10)

        requisitos = ["• Mínimo 8 caracteres.",
            "• No debe tener espacios en blanco.",
            "• Al menos una minúscula, una mayúscula, un número y un carácter especial.",
            "• La contraseña se ingresa dos veces para su confirmación.",]
        for r in requisitos:
            ttk.Label(lf_req, text=r).pack(anchor="w", padx=10, pady=1)
        lf = ttk.LabelFrame(tab, text=" Ingresar Contraseña ")
        lf.pack(fill="x", padx=10, pady=5)
        ttk.Label(lf, text="Contraseña:").grid(row=0, column=0, padx=8, pady=6, sticky="w")
        self.e_pwd1 = ttk.Entry(lf, width=25, show="*")
        self.e_pwd1.grid(row=0, column=1, padx=8, pady=6)
        ttk.Label(lf, text="Confirmar contraseña:").grid(row=1, column=0, padx=8, pady=6, sticky="w")
        self.e_pwd2 = ttk.Entry(lf, width=25, show="*")
        self.e_pwd2.grid(row=1, column=1, padx=8, pady=6)
        ttk.Button(lf, text="Validar Contraseña", command=self._validar_contrasena).grid(
            row=2, column=0, columnspan=2, pady=12)
    def _crear_equipo(self):
        nombre      = self.e_nombre.get().strip()
        universidad = self.e_universidad.get().strip()
        lenguaje    = self.e_lenguaje.get().strip()
        tamano_str  = self.e_tamano.get().strip()
        if not all([nombre, universidad, lenguaje, tamano_str]):
            messagebox.showerror("Campos incompletos", "Todos los campos del equipo son obligatorios.")
            self.log("Campos incompletos al crear el equipo.", es_error=True)
            return
        try:
            tamano = int(tamano_str)
            if tamano < 2 or tamano > 3:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error de tamaño", "El tamaño debe ser un entero entre 2 y 3.")
            self.log("Tamaño de equipo inválido.", es_error=True)
            return
        self.equipo = EquipoMaratonProgramacion(nombre, universidad, lenguaje, tamano)
        self.lbl_resumen.config(
            text=self.equipo.resumen(),
            foreground="#006600")
        self.lbl_equipo_prog.config(
            text=f"Equipo: {nombre}  |  Lenguaje: {lenguaje}",
            foreground="#00008b")
        self.lista_progs.delete(0, "end")
        self.lbl_conteo.config(text="0 / 3 programadores")
        self.log(f"Equipo '{nombre}' creado correctamente.")
    def _agregar_programador(self):
        if self.equipo is None:
            messagebox.showerror(
                "Sin equipo",
                "Primero debe crear un equipo en la pestaña 'Datos del Equipo'.")
            self.log("Intento de agregar programador sin equipo creado.", es_error=True)
            return
        nombre    = self.e_prog_nombre.get().strip()
        apellidos = self.e_prog_apellidos.get().strip()
        if not nombre or not apellidos:
            messagebox.showerror("Campos vacíos", "Nombre y apellidos son obligatorios.")
            self.log("Campos de programador vacíos.", es_error=True)
            return
        try:
            EquipoMaratonProgramacion.validar_nombre_apellido(nombre, "Nombre")
            EquipoMaratonProgramacion.validar_nombre_apellido(apellidos, "Apellidos")
            self.equipo.agregar_programador(nombre, apellidos)
            total = len(self.equipo.get_programadores())
            self.lista_progs.insert("end", f"  {total}. {nombre} {apellidos}")
            self.lbl_conteo.config(text=f"{total} / 3 programadores")
            self.e_prog_nombre.delete(0, "end")
            self.e_prog_apellidos.delete(0, "end")
            estado = f"Programador '{nombre} {apellidos}' agregado al equipo '{self.equipo.nombre}'."
            if self.equipo.esta_completo():
                estado += " ¡Equipo completo!"
            self.log(estado)
        except EquipoLlenoError as e:
            messagebox.showerror("Equipo lleno", str(e))
            self.log(str(e), es_error=True)
        except DatoNumericoError as e:
            messagebox.showerror("Dato inválido", str(e))
            self.log(str(e), es_error=True)
        except LongitudExcedidaError as e:
            messagebox.showerror("Longitud excedida", str(e))
            self.log(str(e), es_error=True)
    def _validar_contrasena(self):
        pwd1 = self.e_pwd1.get()
        pwd2 = self.e_pwd2.get()
        try:
            validar_contrasena(pwd1, pwd2)
            messagebox.showinfo("Contraseña válida", "La contraseña cumple todos los requisitos.")
            self.log("Contraseña válida y confirmada.")
        except ContrasenaInvalidaError as e:
            messagebox.showerror("Contraseña inválida", str(e))
            self.log(str(e), es_error=True)
        except ContrasenasMisMatchError as e:
            messagebox.showerror("No coinciden", str(e))
            self.log(str(e), es_error=True)

if __name__ == "__main__":
    app = App()
    app.mainloop()