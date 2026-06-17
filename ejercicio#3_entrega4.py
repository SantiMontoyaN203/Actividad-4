import tkinter as tk
from tkinter import ttk, messagebox
import math

class CalculosNumericos:
    @staticmethod
    def logaritmo_neperiano(valor: float) -> float:
        if valor <= 0:
            raise ValueError("El valor debe ser estrictamente positivo (> 0) para calcular el logaritmo.")
        return math.log(valor)
    @staticmethod
    def raiz_cuadrada(valor: float) -> float:
        if valor < 0:
            raise ValueError("No se puede calcular la raíz cuadrada de un número negativo.")
        return math.sqrt(valor)
    @staticmethod
    def pendiente_recta(x1: float, y1: float, x2: float, y2: float) -> float:
        if x1 == x2:
            raise ZeroDivisionError("La pendiente es indefinida (división por cero) porque x1 y x2 son iguales.")
        return (y2 - y1) / (x2 - x1)
    @staticmethod
    def punto_medio_recta(x1: float, y1: float, x2: float, y2: float) -> tuple:
        return ((x1 + x2) / 2, (y1 + y2) / 2)
    @staticmethod
    def raices_ecuacion_cuadratica(a: float, b: float, c: float) -> tuple:
        if a == 0:
            raise ValueError("El coeficiente 'a' no puede ser cero en una ecuación cuadrática.")
        discriminante = (b ** 2) - (4 * a * c)
        if discriminante < 0:
            raise ValueError("La ecuación no tiene soluciones en el plano de los números reales (discriminante negativo).")
        raiz1 = (-b + math.sqrt(discriminante)) / (2 * a)
        raiz2 = (-b - math.sqrt(discriminante)) / (2 * a)
        return (raiz1, raiz2)
    @staticmethod
    def convertir_base(numero: int, base: int) -> str:
        if base < 2 or base > 36:
            raise ValueError("La base de destino 'b' debe estar en el rango de 2 a 36.")
        if numero == 0:
            return "0"
        valores_caracteres = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        resultado = ""
        es_negativo = numero < 0
        numero = abs(numero)
        while numero > 0:
            residuo = numero % base
            resultado = valores_caracteres[residuo] + resultado
            numero //= base
        return f"-{resultado}" if es_negativo else resultado

class AppCalculos(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Integral de Cálculos Numéricos - Actividad 4")
        self.geometry("600x450")
        self.configure(bg="#f0f0f0")
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        self.crear_pestaña_log_raiz()
        self.crear_pestaña_rectas()
        self.crear_pestaña_cuadratica()
        self.crear_pestaña_base()
        frame_consola = tk.LabelFrame(self, text=" Monitor de Ejecución y Excepciones ", bg="#f0f0f0", fg="#333", font=("Arial", 10, "bold"))
        frame_consola.pack(fill="both", padx=10, pady=10, side="bottom")
        self.text_log = tk.Text(frame_consola, height=6, wrap="word", font=("Consolas", 10), bg="#222", fg="#fff")
        self.text_log.pack(fill="both", expand=True, padx=5, pady=5)
        self.text_log.tag_config("exito", foreground="#4af626")
        self.text_log.tag_config("error", foreground="#ff5555")
    def actualizar_log(self, mensaje: str, es_error: bool = False):
        self.text_log.config(state="normal")
        etiqueta = "error" if es_error else "exito"
        prefijo = "[❌ ERROR] " if es_error else "[✔ ÉXITO] "
        self.text_log.insert("end", f"{prefijo}{mensaje}\n", etiqueta)
        self.text_log.see("end")
        self.text_log.config(state="disabled")
    def crear_pestaña_log_raiz(self):
        pestana = ttk.Frame(self.notebook)
        self.notebook.add(pestana, text="Log / Raíz")
        lbl_f1 = ttk.LabelFrame(pestana, text=" Logaritmo Neperiano ")
        lbl_f1.pack(fill="x", padx=10, pady=10)
        ttk.Label(lbl_f1, text="Ingrese número:").grid(row=0, column=0, padx=5, pady=5)
        self.ent_log = ttk.Entry(lbl_f1)
        self.ent_log.grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(lbl_f1, text="Calcular LN", command=self.proc_logaritmo).grid(row=0, column=2, padx=5, pady=5)
        lbl_f2 = ttk.LabelFrame(pestana, text=" Raíz Cuadrada ")
        lbl_f2.pack(fill="x", padx=10, pady=10)
        ttk.Label(lbl_f2, text="Ingrese número:").grid(row=0, column=0, padx=5, pady=5)
        self.ent_raiz = ttk.Entry(lbl_f2)
        self.ent_raiz.grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(lbl_f2, text="Calcular Raíz", command=self.proc_raiz).grid(row=0, column=2, padx=5, pady=5)
    def crear_pestaña_rectas(self):
        pestana = ttk.Frame(self.notebook)
        self.notebook.add(pestana, text="Pendiente / Punto Medio")
        lbl_f = ttk.LabelFrame(pestana, text=" Datos de la Recta (Coordenadas) ")
        lbl_f.pack(fill="both", expand=True, padx=10, pady=10)
        ttk.Label(lbl_f, text="Punto 1 (x1):").grid(row=0, column=0, padx=5, pady=5)
        self.ent_x1 = ttk.Entry(lbl_f, width=10)
        self.ent_x1.grid(row=0, column=1, padx=5, pady=5)
        ttk.Label(lbl_f, text="Punto 1 (y1):").grid(row=0, column=2, padx=5, pady=5)
        self.ent_y1 = ttk.Entry(lbl_f, width=10)
        self.ent_y1.grid(row=0, column=3, padx=5, pady=5)
        ttk.Label(lbl_f, text="Punto 2 (x2):").grid(row=1, column=0, padx=5, pady=5)
        self.ent_x2 = ttk.Entry(lbl_f, width=10)
        self.ent_x2.grid(row=1, column=1, padx=5, pady=5)
        ttk.Label(lbl_f, text="Punto 2 (y2):").grid(row=1, column=2, padx=5, pady=5)
        self.ent_y2 = ttk.Entry(lbl_f, width=10)
        self.ent_y2.grid(row=1, column=3, padx=5, pady=5)
        btn_frame = ttk.Frame(lbl_f)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=15)
        ttk.Button(btn_frame, text="Calcular Pendiente", command=self.proc_pendiente).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Calcular Punto Medio", command=self.proc_punto_medio).pack(side="left", padx=5)
    def crear_pestaña_cuadratica(self):
        pestana = ttk.Frame(self.notebook)
        self.notebook.add(pestana, text="Ecuación Cuadrática")
        lbl_f = ttk.LabelFrame(pestana, text=" Coeficientes (ax² + bx + c = 0) ")
        lbl_f.pack(fill="both", expand=True, padx=10, pady=10)
        ttk.Label(lbl_f, text="Coeficiente a:").grid(row=0, column=0, padx=5, pady=5)
        self.ent_a = ttk.Entry(lbl_f, width=15)
        self.ent_a.grid(row=0, column=1, padx=5, pady=5)
        ttk.Label(lbl_f, text="Coeficiente b:").grid(row=1, column=0, padx=5, pady=5)
        self.ent_b = ttk.Entry(lbl_f, width=15)
        self.ent_b.grid(row=1, column=1, padx=5, pady=5)
        ttk.Label(lbl_f, text="Coeficiente c:").grid(row=2, column=0, padx=5, pady=5)
        self.ent_c = ttk.Entry(lbl_f, width=15)
        self.ent_c.grid(row=2, column=1, padx=5, pady=5)
        ttk.Button(lbl_f, text="Calcular Raíces", command=self.proc_cuadratica).grid(row=3, column=0, columnspan=2, pady=15)
    def crear_pestaña_base(self):
        pestana = ttk.Frame(self.notebook)
        self.notebook.add(pestana, text="Conversión de Base")
        lbl_f = ttk.LabelFrame(pestana, text=" Convertir de Base 10 a Base 'b' ")
        lbl_f.pack(fill="both", expand=True, padx=10, pady=10)
        ttk.Label(lbl_f, text="Número (Entero Base 10):").grid(row=0, column=0, padx=5, pady=5)
        self.ent_num_base = ttk.Entry(lbl_f, width=15)
        self.ent_num_base.grid(row=0, column=1, padx=5, pady=5)
        ttk.Label(lbl_f, text="Base de destino 'b' (2-36):").grid(row=1, column=0, padx=5, pady=5)
        self.ent_b_destino = ttk.Entry(lbl_f, width=15)
        self.ent_b_destino.grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(lbl_f, text="Convertir", command=self.proc_base).grid(row=2, column=0, columnspan=2, pady=15)
    def proc_logaritmo(self):
        try:
            val = float(self.ent_log.get())
            res = CalculosNumericos.logaritmo_neperiano(val)
            self.actualizar_log(f"Logaritmo Neperiano de {val} = {res:.4f}")
        except ValueError as e:
            # Captura tanto si ingresó letras (float()) como si ingresó un número <= 0 (regla matemática)
            msg = str(e) if "positivo" in str(e) else "Debe ingresar un valor numérico real válido."
            messagebox.showerror("Error de Entrada", msg)
            self.actualizar_log(msg, es_error=True)
    def proc_raiz(self):
        try:
            val = float(self.ent_raiz.get())
            res = CalculosNumericos.raiz_cuadrada(val)
            self.actualizar_log(f"Raíz Cuadrada de {val} = {res:.4f}")
        except ValueError as e:
            msg = str(e) if "negativo" in str(e) else "Debe ingresar un valor numérico real válido."
            messagebox.showerror("Error de Entrada", msg)
            self.actualizar_log(msg, es_error=True)
    def proc_pendiente(self):
        try:
            x1, y1 = float(self.ent_x1.get()), float(self.ent_y1.get())
            x2, y2 = float(self.ent_x2.get()), float(self.ent_y2.get())
            m = CalculosNumericos.pendiente_recta(x1, y1, x2, y2)
            self.actualizar_log(f"La pendiente (m) entre los puntos es = {m:.4f}")
        except ZeroDivisionError as e:
            messagebox.showerror("Error Aritmético", str(e))
            self.actualizar_log(str(e), es_error=True)
        except ValueError:
            msg = "Todas las coordenadas de la recta deben ser números válidos."
            messagebox.showerror("Error de Entrada", msg)
            self.actualizar_log(msg, es_error=True)
    def proc_punto_medio(self):
        try:
            x1, y1 = float(self.ent_x1.get()), float(self.ent_y1.get())
            x2, y2 = float(self.ent_x2.get()), float(self.ent_y2.get())
            mx, my = CalculosNumericos.punto_medio_recta(x1, y1, x2, y2)
            self.actualizar_log(f"El punto medio de la recta es = ({mx:.2f}, {my:.2f})")
        except ValueError:
            msg = "Todas las coordenadas de la recta deben ser números válidos."
            messagebox.showerror("Error de Entrada", msg)
            self.actualizar_log(msg, es_error=True)
    def proc_cuadratica(self):
        try:
            a = float(self.ent_a.get())
            b = float(self.ent_b.get())
            c = float(self.ent_c.get())
            r1, r2 = CalculosNumericos.raices_ecuacion_cuadratica(a, b, c)
            self.actualizar_log(f"Ecuación resuelta con éxito. Raíz 1 = {r1:.4f}, Raíz 2 = {r2:.4f}")
        except ValueError as e:
            msg = str(e) if ("cero" in str(e) or "reales" in str(e)) else "Los coeficientes a, b y c deben ser números reales."
            messagebox.showerror("Error en Ecuación", msg)
            self.actualizar_log(msg, es_error=True)
    def proc_base(self):
        try:
            num = int(self.ent_num_base.get())
            base = int(self.ent_b_destino.get())
            res = CalculosNumericos.convertir_base(num, base)
            self.actualizar_log(f"El número {num} en base {base} es = {res}")
        except ValueError as e:
            msg = str(e) if "rango" in str(e) else "Ambos campos deben contener únicamente números enteros."
            messagebox.showerror("Error de Base", msg)
            self.actualizar_log(msg, es_error=True)

if __name__ == "__main__":
    app = AppCalculos()
    app.mainloop()