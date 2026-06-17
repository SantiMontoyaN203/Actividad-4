import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import os

class LectorArchivosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lector de Archivos (Flujo de Bytes)")
        self.root.geometry("650x550")
        self.root.configure(bg="#2f3640")
        self.fuente_titulo = ("Segoe UI", 14, "bold")
        self.fuente_texto = ("Segoe UI", 10)
        self.fuente_consola = ("Consolas", 11)
        self.ruta_archivo = tk.StringVar()
        self.crear_interfaz()
    def crear_interfaz(self):
        lbl_titulo = tk.Label(self.root, 
            text="Procesador y Lector de Archivos de Texto", 
            font=self.fuente_titulo, 
            fg="#f5f6fa", 
            bg="#2f3640", 
            pady=15)
        lbl_titulo.pack()
        frame_input = tk.Frame(self.root, bg="#2f3640")
        frame_input.pack(fill="x", padx=20, pady=10)
        lbl_archivo = tk.Label(
            frame_input, 
            text="Escribe el nombre/ruta del archivo o selecciónalo:", 
            font=self.fuente_texto, 
            fg="#dcdde1", 
            bg="#2f3640")
        lbl_archivo.pack(anchor="w", pady=(0, 5))
        self.entry_ruta = tk.Entry(
            frame_input, 
            textvariable=self.ruta_archivo, 
            font=self.fuente_texto, 
            bg="#353b48", 
            fg="#f5f6fa", 
            insertbackground="white", 
            relief="flat", 
            bd=5)
        self.entry_ruta.pack(side="left", fill="x", expand=True, padx=(0, 10))
        btn_buscar = tk.Button(
            frame_input, 
            text="Buscar...", 
            command=self.seleccionar_archivo,
            bg="#0097e6", 
            fg="white", 
            font=self.fuente_texto, 
            relief="flat", 
            padx=15, 
            pady=2,
            activebackground="#00a8ff",
            activeforeground="white")
        btn_buscar.pack(side="right")        
        frame_botones = tk.Frame(self.root, bg="#2f3640")
        frame_botones.pack(fill="x", padx=20, pady=15)        
        btn_leer_normal = tk.Button(frame_botones, 
            text="Leer Contenido Normal", 
            command=lambda: self.procesar_archivo(convertir_mayusculas=False),
            bg="#4cd137", 
            fg="white", 
            font=self.fuente_texto, 
            relief="flat", 
            padx=20, 
            pady=5,
            activebackground="#44bd32",
            activeforeground="white")
        btn_leer_normal.pack(side="left", expand=True, fill="x", padx=(0, 10))        
        btn_leer_mayus = tk.Button(frame_botones, 
            text="Convertir a MAYÚSCULAS", 
            command=lambda: self.procesar_archivo(convertir_mayusculas=True),
            bg="#e1b12c", 
            fg="#2f3640", 
            font=self.fuente_texto, 
            relief="flat", 
            padx=20, 
            pady=5,
            activebackground="#fbc531",
            activeforeground="#2f3640")
        btn_leer_mayus.pack(side="right", expand=True, fill="x", padx=(10, 0))        
        lbl_salida = tk.Label(self.root, 
            text="Contenido del archivo:", 
            font=self.fuente_texto, 
            fg="#dcdde1", 
            bg="#2f3640")
        lbl_salida.pack(anchor="w", padx=20, pady=(10, 5))
        self.txt_pantalla = scrolledtext.ScrolledText(self.root, 
            font=self.fuente_consola, 
            bg="#1e222b", 
            fg="#16a700",
            insertbackground="white", 
            relief="flat")
        self.txt_pantalla.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.txt_pantalla.config(state="disabled") # Solo lectura al inicio
    def seleccionar_archivo(self):
        archivo_seleccionado = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
        if archivo_seleccionado:
            self.ruta_archivo.set(archivo_seleccionado)
    def procesar_archivo(self, convertir_mayusculas):
        ruta = self.ruta_archivo.get().strip()
        if not ruta:
            messagebox.showerror("Error", "Por favor, introduce el nombre o selecciona un archivo.")
            return
        if not os.path.exists(ruta):
            messagebox.showerror("Error", f"El archivo '{ruta}' no existe en la localización especificada.")
            return
        try:
            with open(ruta, "rb") as archivo_bytes:
                datos_bytes = archivo_bytes.read()
            try:
                texto = datos_bytes.decode("utf-8")
            except UnicodeDecodeError:
                texto = datos_bytes.decode("latin-1")
            if convertir_mayusculas:
                texto = texto.upper()
            self.txt_pantalla.config(state="normal")
            self.txt_pantalla.delete("1.0", tk.END) 
            self.txt_pantalla.insert(tk.END, texto)
            self.txt_pantalla.config(state="disabled")
        except Exception as e:
            messagebox.showerror("Error de Lectura", f"Ocurrió un problema al leer el archivo:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = LectorArchivosApp(root)
    root.mainloop()