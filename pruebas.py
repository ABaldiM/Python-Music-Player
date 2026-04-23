import tkinter as tk


############################## PARA OBTENER DATOS DE ENTRADA ############################## 
def procesar_entrada():
    texto = cuadro_texto.get()  # Obtener el texto ingresado en el cuadro de texto
    procesar(texto)  # Llamar a la función 'procesar' con el texto como argumento

def procesar(texto):
    print("Texto ingresado:", texto)  # Aquí puedes hacer lo que quieras con el texto ingresado

# Crear la ventana principal
principal = tk.Tk()

# Crear un cuadro de texto
cuadro_texto = tk.Entry(principal)
cuadro_texto.pack()

# Crear un botón para procesar el texto ingresado
boton_procesar = tk.Button(principal, text="Procesar", command=procesar_entrada)
boton_procesar.pack()

principal.mainloop()























############################## PARA HACER MENU ############################## 
import tkinter as tk

def mostrar_mensaje():
    print("Hola, mundo!")

# Crear la ventana principal
principal = tk.Tk()

# Crear un menú principal
menu_principal = tk.Menu(principal)

# Crear un menú "Archivo" con opciones
menu_archivo = tk.Menu(menu_principal, tearoff=0)
menu_archivo.add_command(label="Abrir")
menu_archivo.add_command(label="Guardar")
menu_archivo.add_separator()
menu_archivo.add_command(label="Salir", command=principal.quit)

# Crear un menú "Ayuda" con opciones
menu_ayuda = tk.Menu(menu_principal, tearoff=0)
menu_ayuda.add_command(label="Acerca de", command=mostrar_mensaje)

# Agregar los menús a la barra de menú principal
menu_principal.add_cascade(label="Archivo", menu=menu_archivo)
menu_principal.add_cascade(label="Ayuda", menu=menu_ayuda)

# Asociar la barra de menú con la ventana principal
principal.config(menu=menu_principal)

principal.mainloop()
