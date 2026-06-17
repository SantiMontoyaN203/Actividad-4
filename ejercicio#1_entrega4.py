import tkinter as tk
from tkinter import scrolledtext

class AplicacionExcepciones:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Excepciones - Actividad 4")
        self.root.geometry("550x450")
        self.root.configure(bg="#f4f6f9")
        self.titulo = tk.Label(
            root, 
            text="Panel de Pruebas de Excepciones", 
            font=("Arial", 14, "bold"),
            bg="#f4f6f9",
            fg="#2c3e50")        
        self.titulo.pack(pady=15)
        self.frame_botones = tk.Frame(root, bg="#f4f6f9")
        self.frame_botones.pack(pady=10)
        self.btn_limite = tk.Button(
            self.frame_botones, 
            text="1. Ejecutar Excepción Fuera de Límite", 
            command=self.ejecutar_fuera_de_limite,
            font=("Arial", 10),
            bg="#3498db",
            fg="white",
            width=32,
            relief="flat")   
        self.btn_limite.grid(row=0, column=0, padx=5, pady=5)
        self.btn_formato = tk.Button(
            self.frame_botones, 
            text="2. Ejecutar Excepción Formato Número", 
            command=self.ejecutar_formato_numero,
            font=("Arial", 10),
            bg="#e67e22",
            fg="white",
            width=32,
            relief="flat")        
        self.btn_formato.grid(row=0, column=1, padx=5, pady=5)
        self.btn_limpiar = tk.Button(
            root,
            text="Limpiar Consola Visual",
            command=self.limpiar_consola,
            font=("Arial", 9),
            bg="#95a5a6",
            fg="white",
            relief="flat")
        self.btn_limpiar.pack(pady=5)
        self.lbl_consola = tk.Label(root, text="Salida del Programa (Pantalla):", font=("Arial", 10, "bold"), bg="#f4f6f9")
        self.lbl_consola.pack(anchor="w", padx=25, pady=(10, 2))
        self.consola_visual = scrolledtext.ScrolledText(
            root, 
            width=60, 
            height=12, 
            font=("Courier New", 10),
            bg="#1e1e1e",
            fg="#ffffff",
            insertbackground="white")
        self.consola_visual.pack(padx=20, pady=5)
        
    def registrar_salida(self, texto):
        """Inserta texto en la consola simulada de la interfaz."""
        self.consola_visual.insert(tk.END, texto + "\n")
        self.consola_visual.see(tk.END)
    def limpiar_consola(self):
        """Limpia el contenido del área de texto."""
        self.consola_visual.delete("1.0", tk.END)
    def ejecutar_fuera_de_limite(self):
        self.registrar_salida(">>> [Ejecutando: ExcepciónFueraLímite]")
        try:
            texto = "Programación"
            caracter = texto[14] 
            self.registrar_salida(caracter)
        except IndexError:
            self.registrar_salida("Indice de string por fuera del límite")
        self.registrar_salida("-" * 45)
    def ejecutar_formato_numero(self):
        self.registrar_salida(">>> [Ejecutando: ExcepciónFormatoNúmero]")
        try:
            numero = int("Número")
            self.registrar_salida(str(numero))
        except ValueError:
            self.registrar_salida("Excepción de formato de número")
        finally:
            self.registrar_salida("Ingresando al finally")
        self.registrar_salida("-" * 45)

if __name__ == "__main__":
    ventana = tk.Tk()
    app = AplicacionExcepciones(ventana)
    ventana.mainloop()