import tkinter as tk

class Ventana:
    def __init__(self, master, texto_label, accion_boton):
        self.master = master
        self.master.title("Ventana")
        self.label = tk.Label(self.master, text=texto_label)
        self.label.pack()
        self.boton_accion = tk.Button(self.master, text="Hacer algo", command=accion_boton)
        self.boton_accion.pack()
        self.boton_cerrar = tk.Button(self.master, text="Cerrar", command=self.cerrar_ventana)
        self.boton_cerrar.pack()

    def cerrar_ventana(self):
        self.master.destroy()

# Funciones para diferentes acciones
def accion_boton_1():
    subventana1 = Ventana(tk.Toplevel(), "Esta es la subventana 1", accion_boton_1)
    subventana1.master.title("Subventana 1")

def accion_boton_2():
    subventana2 = Ventana(tk.Toplevel(), "Esta es la subventana 2", accion_boton_2)
    subventana2.master.title("Subventana 2")

def accion_boton_3():
    subventana3 = Ventana(tk.Toplevel(), "Esta es la subventana 3", accion_boton_3)
    subventana3.master.title("Subventana 3")

# Crear la aplicación tkinter
root = tk.Tk()

# Crear instancias de la clase Ventana con diferentes acciones para el botón
ventana1 = Ventana(root, "Ventana 1", accion_boton_1)
#ventana2 = Ventana(root, "Ventana 2", accion_boton_2)
#ventana3 = Ventana(root, "Ventana 3", accion_boton_3)

root.mainloop()
