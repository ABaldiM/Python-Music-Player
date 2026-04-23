import tkinter as tk

# Función que se ejecutará cuando se presione el botón principal
def mostrar_ocultar_botones():
    if boton_secundario1.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_secundario1.grid_remove()
        boton_secundario2.grid_remove()
    else:
        boton_secundario1.grid()
        boton_secundario2.grid()

# Función que se ejecutará cuando se presione un botón secundario
def boton_presionado(numero):
    print("Botón", numero, "presionado")

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Ejemplo de Botones")

# Crear los botones
boton_principal = tk.Button(ventana, text="Principal", command=mostrar_ocultar_botones)
boton_secundario1 = tk.Button(ventana, text="Secundario 1", command=lambda: boton_presionado(2))
boton_secundario2 = tk.Button(ventana, text="Secundario 2", command=lambda: boton_presionado(3))

# Colocar los botones usando grid
boton_principal.grid(row=0, column=0, sticky="w")
boton_secundario1.grid(row=1, column=1, sticky="e")
boton_secundario2.grid(row=2, column=1, sticky="e")

# Ocultar los botones secundarios inicialmente
boton_secundario1.grid_remove()
boton_secundario2.grid_remove()

# Iniciar el bucle de eventos
ventana.mainloop()
