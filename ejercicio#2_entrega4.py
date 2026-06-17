import tkinter as tk
from tkinter import messagebox

class Vendedor:
    def __init__(self, nombre: str, apellidos: str, edad: int):
        self.verificar_edad(edad)
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
    def verificar_edad(self, edad: int):
        if edad < 0 or edad > 120:
            raise ValueError("La edad no puede ser negativa ni mayor a 120")
        if edad < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años")
    def obtener_info(self):
        return f"Nombre: {self.nombre}\nApellidos: {self.apellidos}\nEdad: {self.edad}"

class TablaASCII:
    def __init__(self):
        self.tabla = {}
    def set(self, simbolo: str, numero: int):
        if not simbolo:
            raise ValueError("El parámetro pasado (Símbolo) sea un valor nulo o vacío")
        self.tabla[simbolo] = numero
    def get(self, simbolo: str) -> int:
        if not simbolo:
            raise ValueError("El parámetro pasado (Símbolo) sea un valor nulo o vacío")
        if simbolo not in self.tabla:
            raise ValueError("Símbolo inexistente en la tabla")
        return self.tabla[simbolo]

class AppSistema(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Vendedor & Tabla ASCII - Actividad 4")
        self.geometry("500x580")
        self.resizable(False, False)
        self.tabla_ascii = TablaASCII()
        self.crear_componentes()
    def crear_componentes(self):
        frame_vendedor = tk.LabelFrame(self, text=" Registro de Vendedor ", padx=15, pady=10)
        frame_vendedor.pack(fill="x", padx=15, pady=10)
        tk.Label(frame_vendedor, text="Nombre:").grid(row=0, column=0, sticky="w", pady=3)
        self.entry_nombre = tk.Entry(frame_vendedor, width=30)
        self.entry_nombre.grid(row=0, column=1, pady=3, padx=5)
        tk.Label(frame_vendedor, text="Apellidos:").grid(row=1, column=0, sticky="w", pady=3)
        self.entry_apellidos = tk.Entry(frame_vendedor, width=30)
        self.entry_apellidos.grid(row=1, column=1, pady=3, padx=5)
        tk.Label(frame_vendedor, text="Edad:").grid(row=2, column=0, sticky="w", pady=3)
        self.entry_edad = tk.Entry(frame_vendedor, width=10)
        self.entry_edad.grid(row=2, column=1, sticky="w", pady=3, padx=5)
        btn_crear = tk.Button(frame_vendedor, text="Intentar Instanciar Objeto Vendedor", command=self.procesar_vendedor, bg="#4CAF50", fg="white")
        btn_crear.grid(row=3, column=0, columnspan=2, pady=10)
        frame_ascii = tk.LabelFrame(self, text=" Ejercicios Propuestos: Tabla ASCII ", padx=15, pady=10)
        frame_ascii.pack(fill="x", padx=15, pady=10)
        tk.Label(frame_ascii, text="Símbolo:").grid(row=0, column=0, sticky="w", pady=3)
        self.entry_simbolo = tk.Entry(frame_ascii, width=10)
        self.entry_simbolo.grid(row=0, column=1, sticky="w", pady=3, padx=5)
        tk.Label(frame_ascii, text="Número (para set):").grid(row=1, column=0, sticky="w", pady=3)
        self.entry_numero = tk.Entry(frame_ascii, width=10)
        self.entry_numero.grid(row=1, column=1, sticky="w", pady=3, padx=5)
        frame_botones = tk.Frame(frame_ascii)
        frame_botones.grid(row=2, column=0, columnspan=2, pady=10)
        btn_set = tk.Button(frame_botones, text="Guardar (set)", command=self.procesar_set, width=12)
        btn_set.pack(side="left", padx=5)
        btn_get = tk.Button(frame_botones, text="Recuperar (get)", command=self.procesar_get, width=12)
        btn_get.pack(side="left", padx=5)
        frame_log = tk.LabelFrame(self, text=" Monitor de Salida / Excepciones Detectadas ", padx=15, pady=10)
        frame_log.pack(fill="both", expand=True, padx=15, pady=10)
        self.text_log = tk.Text(frame_log, height=6, wrap="word", bg="#f4f4f4", state="disabled")
        self.text_log.pack(fill="both", expand=True)
    def actualizar_log(self, mensaje, es_error=False):
        self.text_log.config(state="normal")
        self.text_log.delete("1.0", tk.END)
        if es_error:
            prefijo = "[EXCEPCIÓN CAPTURADA]: "
            self.text_log.insert(tk.END, f"{prefijo}{mensaje}")
            self.text_log.tag_add("error", "1.0", f"1.{len(prefijo)}")
            self.text_log.tag_config("error", foreground="red", font=("Arial", 10, "bold"))
        else:
            prefijo = "[OPERACIÓN EXITOSA]: "
            self.text_log.insert(tk.END, f"{prefijo}{mensaje}")
            self.text_log.tag_add("exito", "1.0", f"1.{len(prefijo)}")
            self.text_log.tag_config("exito", foreground="green", font=("Arial", 10, "bold"))
        self.text_log.config(state="disabled")
    def procesar_vendedor(self):
        nombre = self.entry_nombre.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        edad_raw = self.entry_edad.get().strip()
        try:
            if not edad_raw:
                raise ValueError("La edad no puede estar vacía")
            if not edad_raw.isdigit() and not (edad_raw.startswith('-') and edad_raw[1:].isdigit()):
                raise ValueError("La edad debe ser un número entero")    
            edad = int(edad_raw)
            vendedor = Vendedor(nombre, apellidos, edad)
            resultado = f"Objeto Vendedor creado con éxito.\n\n{vendedor.obtener_info()}"
            self.actualizar_log(resultado, es_error=False)
            messagebox.showinfo("Éxito", "Vendedor instanciado correctamente.")
        except ValueError as e:
            self.actualizar_log(e, es_error=True)
            messagebox.showerror("Error del Constructor", f"Excepción detectada:\n{e}")
    def procesar_set(self):
        simbolo = self.entry_simbolo.get()
        num_raw = self.entry_numero.get().strip()
        try:
            if not num_raw:
                raise ValueError("Debe ingresar un número para asociar al símbolo")
            if not num_raw.isdigit():
                raise ValueError("El valor de la tabla debe ser un número entero")
            numero = int(num_raw)
            self.tabla_ascii.set(simbolo, numero)
            self.actualizar_log(f"Símbolo '{simbolo}' guardado con el valor {numero}.", es_error=False)
            self.entry_simbolo.delete(0, tk.END)
            self.entry_numero.delete(0, tk.END)
        except ValueError as e:
            self.actualizar_log(e, es_error=True)
            messagebox.showerror("Error en set()", str(e))
    def procesar_get(self):
        simbolo = self.entry_simbolo.get()
        try:
            numero = self.tabla_ascii.get(simbolo)
            self.actualizar_log(f"El valor numérico asociado al símbolo '{simbolo}' es: {numero}", es_error=False)
        except ValueError as e:
            self.actualizar_log(e, es_error=True)
            messagebox.showerror("Error en get()", str(e))

if __name__ == "__main__":
    app = AppSistema()
    app.mainloop()