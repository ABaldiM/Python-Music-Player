import tkinter as tk
from tkinter import filedialog

def abrir_ventana():
    
    # Abre una ventana de selección de archivos y obtiene el archivo seleccionado
    archivo_seleccionado = filedialog.askopenfilename(title="Seleccionar archivo", filetypes=[("Archivos de audio", "*.mp3;*.wav")])
    if archivo_seleccionado:
        print("Archivo seleccionado:", archivo_seleccionado)

# Configuración de la ventana principal
root = tk.Tk()
root.title("Selección de Archivos de Audio")

# Botón para abrir la ventana de selección de archivos
boton = tk.Button(root, text="Seleccionar archivo de audio", command=abrir_ventana)
boton.pack(pady=10)

# Ejecutar el bucle principal de la interfaz gráfica
root.mainloop()
