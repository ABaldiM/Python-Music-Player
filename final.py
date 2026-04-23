import tkinter as tk
from tkinter import font, PhotoImage


################################################### BACKEND ###################################################

# Funcion para cargar los datos del sistema

def CargarDatos():
    # Vuelve todas las listas globales para que se pueda acceder a estas desde cualquier parte
    # del codigo
    global DiccionarioPropietarios
    global DiccionarioPlaylist
    global DiccionarioArtistas
    global DiccionarioCanciones
    global DiccionarioAlbums
    global DiccionarioGeneros
    global DiccionarioAdministradores


    # Para cargar los administradores
    DiccionarioAdministradores = {}
    Administradores = open('Administrador.txt', 'r')
    for linea in Administradores:
        Lista_Linea_Archivo = linea.split(";")
        Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1] = Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1].replace("\n", "")
        if(DiccionarioAdministradores == {}):
            DiccionarioAdministradores[Lista_Linea_Archivo[0]] = Lista_Linea_Archivo[1]
        else:
            if(not Lista_Linea_Archivo[0] in DiccionarioAdministradores): 
                DiccionarioAdministradores[Lista_Linea_Archivo[0]] = Lista_Linea_Archivo[1]
    Administradores.close()

    # Para cargar los generos
    DiccionarioGeneros = {}
    Generos = open('Genero.txt', 'r')
    for linea in Generos:
        Lista_Linea_Archivo = linea.split(";")
        Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1] = Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1].replace("\n", "")
        if(DiccionarioGeneros == {}):
            DiccionarioGeneros[Lista_Linea_Archivo[0]] = Lista_Linea_Archivo[1]
        else:
            if(not Lista_Linea_Archivo[0] in DiccionarioGeneros): 
                DiccionarioGeneros[Lista_Linea_Archivo[0]] = Lista_Linea_Archivo[1]
    Generos.close()
    #print(DiccionarioGeneros)

    # Para cargar las canciones
    DiccionarioCanciones={}
    Canciones = open('Canciones.txt', 'r')
    for linea in Canciones:
        Lista_Linea_Archivo = linea.split(";")
        Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1] = Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1].replace("\n", "")
        if(DiccionarioCanciones == {}):
            DiccionarioCanciones[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodArtista":Lista_Linea_Archivo[2], "CodAlbum":Lista_Linea_Archivo[3], "CodGenero":Lista_Linea_Archivo[4], "CodPlaylist":Lista_Linea_Archivo[5]}
        else:
            if(not Lista_Linea_Archivo[0] in DiccionarioCanciones):
                DiccionarioCanciones[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodArtista":Lista_Linea_Archivo[2], "CodAlbum":Lista_Linea_Archivo[3], "CodGenero":Lista_Linea_Archivo[4], "CodPlaylist":Lista_Linea_Archivo[5]}
    Canciones.close()
    #print(DiccionarioCanciones)

    # Para cargar los albums
    DiccionarioAlbums={}
    Albums = open('Album.txt', 'r')
    for linea in Albums:
        Lista_Linea_Archivo = linea.split(";")
        Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1] = Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1].replace("\n", "")
        if(DiccionarioAlbums == {}):
            DiccionarioAlbums[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodArtista":Lista_Linea_Archivo[2]}
        else:
            if(not Lista_Linea_Archivo[0] in DiccionarioAlbums):
                DiccionarioAlbums[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodArtista":Lista_Linea_Archivo[2]}
    Albums.close()
    #print(DiccionarioAlbums)

    # Para cargar los artistas
    DiccionarioArtistas={}
    Artistas = open('Artista.txt', 'r')
    for linea in Artistas:
        Lista_Linea_Archivo = linea.split(";")
        Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1] = Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1].replace("\n", "")
        if(DiccionarioArtistas == {}):
            DiccionarioArtistas[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodGenero":Lista_Linea_Archivo[2]}
        else:
            if(not Lista_Linea_Archivo[0] in DiccionarioArtistas):
                DiccionarioArtistas[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodGenero":Lista_Linea_Archivo[2]}
    Artistas.close()
    #print(DiccionarioArtistas)

    # Para cargar los propietarios
    DiccionarioPropietarios={}
    Propietarios = open('Propietario.txt', 'r')
    for linea in Propietarios:
        Lista_Linea_Archivo = linea.split(";")
        Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1] = Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1].replace("\n", "")
        if(DiccionarioPropietarios == {}):
            DiccionarioPropietarios[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "NumMembresia":Lista_Linea_Archivo[2], "Estado":Lista_Linea_Archivo[3]}
        else:
            if(not Lista_Linea_Archivo[0] in DiccionarioPropietarios):
                DiccionarioPropietarios[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "NumMembresia":Lista_Linea_Archivo[2], "Estado":Lista_Linea_Archivo[3]}
    Propietarios.close()
    #print(DiccionarioPropietarios)

    # Para cargar las playlist
    DiccionarioPlaylist={}
    Playlist = open('Playlist.txt', 'r')
    for linea in Playlist:
        Lista_Linea_Archivo = linea.split(";")
        Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1] = Lista_Linea_Archivo[len(Lista_Linea_Archivo) - 1].replace("\n", "")
        if(DiccionarioPlaylist == {}):
            DiccionarioPlaylist[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodPropietario":Lista_Linea_Archivo[2]}
        else:
            if(not Lista_Linea_Archivo[0] in DiccionarioPlaylist):
                DiccionarioPlaylist[Lista_Linea_Archivo[0]] = {"Nombre:": Lista_Linea_Archivo[1], "CodPropietario":Lista_Linea_Archivo[2]}
    Playlist.close()

CargarDatos()

########################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE INSERCION **************

def InsertarCancion(codigo_cancion, nombre_cancion, codigo_artista, codigo_album, codigo_genero, codigo_playlist): # Listo
    # Verifica que no exista otra cancion con el mismo codigo
    if(codigo_cancion in DiccionarioCanciones):
        return "No pueden haber dos canciones con el mismo codigo"

    if(not codigo_artista in DiccionarioArtistas):
        return "No existe el codigo de artista"
    
    if(not codigo_album in DiccionarioAlbums):
        return "No existe el codigo de album"

    if(not codigo_genero in DiccionarioGeneros):
        return "No existe el codigo de genero"

    if(not codigo_playlist in DiccionarioPlaylist):
        return "No existe el codigo de playlist"


    sub_diccionario_artista = DiccionarioArtistas[codigo_artista] # Saca el subdiccionario de dependiendo del codigo del artista (en otras palabra, saca los datos relacionados del codigo del artista)
    
    if(not sub_diccionario_artista["CodGenero"] in DiccionarioGeneros):
        return "El codigo de genero ligado al artista no existe"

    sub_diccionario_album = DiccionarioAlbums[codigo_album] # Saca el subdiccionario de dependiendo del codigo del album (en otras palabra, saca los datos relacionados del codigo del album)

    if(not sub_diccionario_album["CodArtista"] in DiccionarioArtistas):
        return "El codigo de artista ligado al album no existe"
    
    if(not codigo_artista == sub_diccionario_album["CodArtista"]): # Revisa si el codigo de artista esta relacionado con el album
        return "El codigo de album no esta relacionado con el artista"

    if(not codigo_genero == sub_diccionario_artista["CodGenero"]): # Revisa si el codigo de genero esta relacionado con el artista
        return "El codigo de artista no esta relacionado con el genero"

    sub_diccionario_playlist = DiccionarioPlaylist[codigo_playlist] # Saca el subdiccionario de dependiendo del codigo de playlist (en otras palabra, saca los datos relacionados del codigo del playlist)

    if(not sub_diccionario_playlist["CodPropietario"] in DiccionarioPropietarios):
        return "El codigo de propietario ligado a la playlist no existe"

    sub_diccionario_propietario = DiccionarioPropietarios[sub_diccionario_playlist["CodPropietario"]] 

    # Verifica si el codigo de propietario esta activo
    if(sub_diccionario_propietario["Estado"] == '0'):  
        return "El propietario no se encuentra activo"

    DiccionarioCanciones[codigo_cancion] = {"Nombre:": nombre_cancion, "CodArtista":codigo_artista, "CodAlbum":codigo_album, "CodGenero":codigo_genero, "CodPlaylist":codigo_playlist}
    return DiccionarioCanciones

def InsertarArtista(codigo_artista, nombre_artista, codigo_genero): # Listo
    # Verificar que el codigo no este repetido
    if(codigo_artista in DiccionarioArtistas):
        return "No pueden existir dos artistas con el mismo codigo"

    # Verifica si el codigo de genero existe y en caso de que sea verdadero añade el artista a la lista
    if(not codigo_genero in DiccionarioGeneros):
        return "El código de genero no existe"    
        
    DiccionarioArtistas[codigo_artista] = {"Nombre:": nombre_artista, "CodGenero":codigo_genero}
    return DiccionarioArtistas

def InsertarAlbum(codigo_album, nombre_album, codigo_artista): # Listo
    # For para validar que no exista otro album con el mismo codigo
    if(codigo_album in DiccionarioAlbums):
        return "No pueden haber dos albumes con el mismo codigo"
    
    # Verifica si el codigo de artista existe
    if(not codigo_artista in DiccionarioArtistas):
        return "El codigo de artista no existe"

    # Verifica si el codigo de genero ligado al artista existe
    sub_diccionario_artista = DiccionarioArtistas[codigo_artista]

    if(not sub_diccionario_artista["CodGenero"] in DiccionarioGeneros):
        return "El codigo de genero ligado al artista no existe"

    DiccionarioAlbums[codigo_album] = {"Nombre:": nombre_album, "CodArtista":codigo_artista}
    return DiccionarioAlbums

def InsertarPropietario(codigo_propietario, nombre_propietario, nummembresia, estado): # Listo
    existe = False
    if(codigo_propietario in DiccionarioPropietarios):
        return "No pueden existir dos propietarios con el mismo código"
    for llave in DiccionarioPropietarios:
        sub_diccionario = DiccionarioPropietarios[llave]
        if(nummembresia in sub_diccionario["NumMembresia"]):
            existe = True
    if(existe == True):
        return "El numero de membresia esta repetido"
    if(estado == '0' or estado == '1'):
        DiccionarioPropietarios[codigo_propietario] = {"Nombre:": nombre_propietario, "NumMembresia":nummembresia, "Estado":estado}
        return DiccionarioPropietarios
    return "El estado no es valido"

def InsertarPlayList(codigo_playlist,nombre_playlist,codigo_propietario): # Listo
    # For para validar que no exista otra playlist con el mismo codigo
    if(codigo_playlist in DiccionarioPlaylist):
        return "No pueden existir dos playlist con el mismo código"
    
    # Verifica si el codigo de propietario existe y en caso de que sea verdadero añade la playlist a la lista
    if(not codigo_propietario in DiccionarioPropietarios):  
        return "El código de propietario no existe"
    
    sub_diccionario_propietario = DiccionarioPropietarios[codigo_propietario] 

    # Verifica si el codigo de propietario esta activo
    if(sub_diccionario_propietario["Estado"] == '0'):  
        return "El propietario no se encuentra activo"

    DiccionarioPlaylist[codigo_playlist] = {"Nombre:": nombre_playlist, "CodPropietario":codigo_propietario}
    return DiccionarioPlaylist

def InsertarGenero(codigo_genero, nombre_genero): # Listo
    if(codigo_genero in DiccionarioGeneros):
       return "No pueden existir dos generos con el mismo codigo"

    DiccionarioGeneros[codigo_genero] = nombre_genero 
    return DiccionarioGeneros

########################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE BUSQUEDA **************  

def BuscarCancion(buscar_codigo_cancion, buscar_codigo_artista, buscar_codigo_album, buscar_codigo_genero, buscar_codigo_playlist): # Listo
    if(buscar_codigo_cancion in DiccionarioCanciones): # Revisa si el codigo de cancion existe
        if(buscar_codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
            if(buscar_codigo_album in DiccionarioAlbums): # Revisa si el codigo de album existe
                if(buscar_codigo_genero in DiccionarioGeneros): # Revisa si el codigo de genero existe
                    if(buscar_codigo_playlist in DiccionarioPlaylist): # Revisa si el codigo de playlist existe
                        sub_diccionario_artista = DiccionarioArtistas[buscar_codigo_artista]
                        if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                            if(sub_diccionario_artista["CodGenero"] == buscar_codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                                sub_diccionario_album = DiccionarioAlbums[buscar_codigo_album]
                                if(sub_diccionario_album["CodArtista"] == buscar_codigo_artista): # Revisa si el album que se ingreso esta relacionado con el artista que se ingreso
                                    sub_diccionario_playlist = DiccionarioPlaylist[buscar_codigo_playlist]
                                    if(sub_diccionario_playlist["CodPropietario"] in DiccionarioPropietarios): # Verificar si el codigo de propietario ligado a la playlist existe 
                                        return DiccionarioCanciones[buscar_codigo_cancion]
                                    else:
                                        return "El codigo de propietario ligado a la playlist no existe"
                                else:
                                    return "El codigo de artista no esta relacionado con el codigo de album"
                            else:
                                return "El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos"
                        else:
                            return "El codigo de genero ligado con el artista no existe"
                    else:
                        return "El codigo de playlist no existe"
                else:
                    return "El codigo de genero no existe"
            else:
                return "El codigo de album no existe"
        else:
            return "El codigo de artista no existe"
    else:
        return "El codigo de cancion no existe"

def BuscarArtista(buscar_codigo_artista, buscar_codigo_genero): # Listo (Ver si este mismo codigo sirve para Playlist)
    if(buscar_codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
        if(buscar_codigo_genero in DiccionarioGeneros): # Revisa si el codigo de genero existe
            sub_diccionario_artista = DiccionarioArtistas[buscar_codigo_artista]
            if(sub_diccionario_artista["CodGenero"] == buscar_codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                    return DiccionarioArtistas[buscar_codigo_artista]
                else:
                    return "El codigo de genero ligado con el artista no existe"
            else:
                return "El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos"
        else:
            return "No existe el codigo de genero"
    else:
        return "No existe el codigo de artista"   

def BuscarAlbum(buscar_codigo_album, buscar_codigo_artista): # Listo
    if(buscar_codigo_album in DiccionarioAlbums): # Revisa si el codigo de album existe
        if(buscar_codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
            sub_diccionario_artista = DiccionarioArtistas[buscar_codigo_artista]
            if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                sub_diccionario_album = DiccionarioAlbums[buscar_codigo_album]
                if(sub_diccionario_album["CodArtista"] == buscar_codigo_artista): # Revisa si el album que se ingreso esta relacionado con el artista que se ingreso
                    return DiccionarioAlbums[buscar_codigo_album]
                else:
                    return "El codigo de artista no esta relacionado con el codigo de album"
            else:
                return "El codigo de genero ligado con el artista no existe"
        else:
            return "No existe el codigo de artista"
    else:
        return "No existe el codigo de album" 

def BuscarPropietario(buscar_codigo_propietario): # Listo
    if(buscar_codigo_propietario in DiccionarioPropietarios):

        # Verifica si el codigo de propietario esta activo
        if(DiccionarioPropietarios[buscar_codigo_propietario]["Estado"] == '0'):  
            return False      
        
        return True # Ingresa al diccionario y retorna el sub_diccionario en base al codigo de propietario
    else:
        return False

def BuscarPlayList(buscar_codigo_propietario,buscar_codigo_playlist): # Listo (Revisar validacion)
    if(buscar_codigo_playlist in DiccionarioPlaylist):
        if(buscar_codigo_propietario in DiccionarioPropietarios):
            sub_diccionario_playlist = DiccionarioPlaylist[buscar_codigo_playlist]
            if(sub_diccionario_playlist["CodPropietario"] == buscar_codigo_propietario): # Verificar si esta validacion es correcta
                return DiccionarioPlaylist[buscar_codigo_playlist]
            else:
                return "El codigo de propietario no esta relacionado con el codigo de playlist"
        else:
            return "No existe el codigo de propietario"
    else:
        return "No existe el codigo de playlist"

def BuscarGenero(buscar_codigo_genero): # Listo
    if(buscar_codigo_genero in DiccionarioGeneros):
        return DiccionarioGeneros[buscar_codigo_genero] # Ingresa al diccionario y retorna el sub_diccionario en base al codigo de propietario
    else:
        return "El codigo de genero no existe"




################################################### FRONTEND ###################################################

######################################################################################################################################################################################################################################################################################################################
# Ventana Menu
# Funciones de la ventana menu

def MenuPrincipal(administrador = False):
    global VentanaMenu 
    global txtBox_codigo
    global labelError
    VentanaMenu = tk.Tk()
        
    VentanaMenu.configure(bg="lightblue")
    Estilos = {"bg":"lightblue"}
    
    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Menus = font.Font(family="Arial", size="10")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")

    # Configuracion de VentanaMenu
    VentanaMenu.state("zoomed")
    VentanaMenu.title("Menu Principal")

    # Menu de la parte superior de la ventana
    menu_principal = tk.Menu(VentanaMenu)

    # Menu para el mantenimiento
    menu_matenimiento = tk.Menu(menu_principal, tearoff=0)
    menu_principal.add_cascade(label="Mantenimiento", menu=menu_matenimiento, font=Fuente_Menus)

    # Submenus de mantenimiento (Insercion)
    submenu_mantenimiento_insercion = tk.Menu(menu_matenimiento, tearoff=0)
    submenu_mantenimiento_insercion.add_command(label="Insertar Administrador")
    submenu_mantenimiento_insercion.add_command(label="Insertar Propietario")
    submenu_mantenimiento_insercion.add_command(label="Insertar Playlist")
    submenu_mantenimiento_insercion.add_command(label="Insertar Género")
    submenu_mantenimiento_insercion.add_command(label="Insertar Album")
    submenu_mantenimiento_insercion.add_command(label="Insertar Artista")
    submenu_mantenimiento_insercion.add_command(label="Insertar Canción")
    menu_matenimiento.add_cascade(label="Insertar", menu=submenu_mantenimiento_insercion)
    
    # Submenus de mantenimiento (Modificación)
    submenu_mantenimiento_modificacion = tk.Menu(menu_matenimiento, tearoff=0)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Administrador")
    submenu_mantenimiento_modificacion.add_command(label="Modificar Propietario")
    submenu_mantenimiento_modificacion.add_command(label="Modificar Playlist")
    submenu_mantenimiento_modificacion.add_command(label="Modificar Género")
    submenu_mantenimiento_modificacion.add_command(label="Modificar Album")
    submenu_mantenimiento_modificacion.add_command(label="Modificar Artista")
    submenu_mantenimiento_modificacion.add_command(label="Modificar Canción")
    menu_matenimiento.add_cascade(label="Modificar", menu=submenu_mantenimiento_modificacion)

    # Submenus de mantenimiento (Consulta)
    submenu_mantenimiento_consulta = tk.Menu(menu_matenimiento, tearoff=0)
    submenu_mantenimiento_consulta.add_command(label="Consultar Administrador")
    submenu_mantenimiento_consulta.add_command(label="Consultar Propietario")
    submenu_mantenimiento_consulta.add_command(label="Consultar Playlist")
    submenu_mantenimiento_consulta.add_command(label="Consultar Género")
    submenu_mantenimiento_consulta.add_command(label="Consultar Album")
    submenu_mantenimiento_consulta.add_command(label="Consultar Artista")
    submenu_mantenimiento_consulta.add_command(label="Consultar Canción")
    menu_matenimiento.add_cascade(label="Consultar", menu=submenu_mantenimiento_consulta)



    # Submenus de mantenimiento (Eliminacion)
    submenu_mantenimiento_eliminacion = tk.Menu(menu_matenimiento, tearoff=0)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Administrador")
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Propietario")
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Playlist")
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Género")
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Album")
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Artista")
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Canción")
    menu_matenimiento.add_cascade(label="Eliminar", menu=submenu_mantenimiento_eliminacion)










    # Menu para los reportes
    menu_reportes = tk.Menu(menu_principal, tearoff=0)
    menu_reportes.add_command(label="Inserción", font=Fuente_Menus)
    menu_reportes.add_command(label="Modificación", font=Fuente_Menus)
    menu_reportes.add_command(label="Consultas", font=Fuente_Menus)
    menu_reportes.add_command(label="Eliminación", font=Fuente_Menus)
    menu_principal.add_cascade(label="Reportes", menu=menu_reportes, font=Fuente_Menus)

    # Menu para la facturacion
    menu_facturacion = tk.Menu(menu_principal, tearoff=0)
    menu_facturacion.add_command(label="Inserción", font=Fuente_Menus)
    menu_facturacion.add_command(label="Modificación", font=Fuente_Menus)
    menu_facturacion.add_command(label="Consultas", font=Fuente_Menus)
    menu_facturacion.add_command(label="Eliminación", font=Fuente_Menus)
    menu_principal.add_cascade(label="Facturación", menu=menu_facturacion, font=Fuente_Menus)

    # Menu para el reproductor
    menu_reproductor = tk.Menu(menu_principal, tearoff=0)
    menu_reproductor.add_command(label="Inserción", font=Fuente_Menus)
    menu_reproductor.add_command(label="Modificación", font=Fuente_Menus)
    menu_reproductor.add_command(label="Consultas", font=Fuente_Menus)
    menu_reproductor.add_command(label="Eliminación", font=Fuente_Menus)
    menu_principal.add_cascade(label="Reproductor", menu=menu_reproductor, font=Fuente_Menus)

    # Menu para los acerca de
    menu_acerca_de = tk.Menu(menu_principal, tearoff=0)
    menu_acerca_de.add_command(label="Inserción", font=Fuente_Menus)
    menu_acerca_de.add_command(label="Modificación", font=Fuente_Menus)
    menu_acerca_de.add_command(label="Consultas", font=Fuente_Menus)
    menu_acerca_de.add_command(label="Eliminación", font=Fuente_Menus)
    menu_principal.add_cascade(label="Acerca de", menu=menu_acerca_de, font=Fuente_Menus)

    # Menu para los contactos
    menu_contactos = tk.Menu(menu_principal, tearoff=0)
    menu_contactos.add_command(label="Inserción", font=Fuente_Menus)
    menu_contactos.add_command(label="Modificación", font=Fuente_Menus)
    menu_contactos.add_command(label="Consultas", font=Fuente_Menus)
    menu_contactos.add_command(label="Eliminación", font=Fuente_Menus)
    menu_principal.add_cascade(label="Contacto", menu=menu_contactos, font=Fuente_Menus)
    
    # Asociar la barra de menú con la ventana principal
    VentanaMenu.config(menu=menu_principal)

    if(administrador == False):
        menu_matenimiento.entryconfigure(0, state=tk.DISABLED)
        menu_matenimiento.entryconfigure(1, state=tk.DISABLED)
        menu_matenimiento.entryconfigure(3, state=tk.DISABLED)



        


    # Establecer objetos de la VentanaMenu
    # Botones
    bnt_administrador = tk.Button(VentanaMenu, text="Administrador", font=Fuente_Textos, command=SacarDatosAdministrador)
    bnt_propietario = tk.Button(VentanaMenu, text="Propietario", font=Fuente_Textos, command=SacarDatosPropietario)
    # Labels
    label1 = tk.Label(VentanaMenu, text="Ventana Inicial", font=Fuente_Titulo)
    label2 = tk.Label(VentanaMenu, text="Ingrese su codigo: ", font=Fuente_Titulo)
    label3 = tk.Label(VentanaMenu, text="Seleccione su rol: ", font=Fuente_Titulo)
    labelError = tk.Label(VentanaMenu, text="", font=Fuente_Titulo)
    # Imagenes
    imagen1 = PhotoImage(file="inicio.png")
    Imagen = tk.Label(VentanaMenu, image=imagen1)
    # TextBox
    txtBox_codigo = tk.Entry(VentanaMenu,font=Fuente_Textos)

    # Estilos de los objetos
    label1.configure(Estilos)
    label2.configure(Estilos)
    label3.configure(Estilos)
    labelError.configure(Estilos)

    # Para configurar las columnas
    VentanaMenu.grid_columnconfigure(0, weight=1)
    VentanaMenu.grid_columnconfigure(1, weight=1)
    VentanaMenu.grid_columnconfigure(2, weight=1)

    # Para configurar las filas
    VentanaMenu.grid_columnconfigure(0, weight=1)
    VentanaMenu.grid_columnconfigure(1, weight=1)
    VentanaMenu.grid_columnconfigure(2, weight=1)


    # Dibujar en la pantalla




    VentanaMenu.mainloop()




######################################################################################################################################################################################################################################################################################################################

# Ventana Principal (Inicio Sesion)
# Funciones de la ventana principal (Inicio Sesion)
def VentanaInicial():
    global VentanaInicio 
    global txtBox_codigo
    global labelError
    VentanaInicio = tk.Tk()
        
    VentanaInicio.configure(bg="lightblue")
    Estilos = {"bg":"lightblue"}


    # Configuracion de VentanaInicio
    VentanaInicio.state("zoomed")
    VentanaInicio.title("Ventana Principal")

    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")

    # Establecer objetos de la VentanaInicio
    # Botones
    bnt_administrador = tk.Button(VentanaInicio, text="Administrador", font=Fuente_Textos, command=SacarDatosAdministrador)
    bnt_propietario = tk.Button(VentanaInicio, text="Propietario", font=Fuente_Textos, command=SacarDatosPropietario)
    # Labels
    label1 = tk.Label(VentanaInicio, text="Ventana Inicial", font=Fuente_Titulo)
    label2 = tk.Label(VentanaInicio, text="Ingrese su codigo: ", font=Fuente_Titulo)
    label3 = tk.Label(VentanaInicio, text="Seleccione su rol: ", font=Fuente_Titulo)
    labelError = tk.Label(VentanaInicio, text="", font=Fuente_Titulo)
    # Imagenes
    imagen1 = PhotoImage(file="inicio.png")
    Imagen = tk.Label(VentanaInicio, image=imagen1)
    # TextBox
    txtBox_codigo = tk.Entry(VentanaInicio,font=Fuente_Textos)

    # Estilos de los objetos
    label1.configure(Estilos)
    label2.configure(Estilos)
    label3.configure(Estilos)
    labelError.configure(Estilos)

    # Para configurar las columnas
    VentanaInicio.grid_columnconfigure(0, weight=1)
    VentanaInicio.grid_columnconfigure(1, weight=1)
    VentanaInicio.grid_columnconfigure(2, weight=1)

    # Para configurar las filas
    VentanaInicio.grid_columnconfigure(0, weight=1)
    VentanaInicio.grid_columnconfigure(1, weight=1)
    VentanaInicio.grid_columnconfigure(2, weight=1)


    # Dibujar en la pantalla
    label1.grid(row=1, column=1, padx=10, pady=10)
    label2.grid(row=2, column=1, padx=10, pady=10)
    txtBox_codigo.grid(row=3, column=1, padx=10, pady=10)
    label3.grid(row=4, column=1, padx=10, pady=10)
    bnt_administrador.grid(row=5, column=1, padx=10, pady=10)
    bnt_propietario.grid(row=6, column=1, padx=10, pady=10)
    labelError.grid(row=7, column=1, padx=10, pady=10)
    Imagen.grid(row=8, column=1, padx=10, pady=10)
    VentanaInicio.mainloop()

def BuscarAdministradorInicioSesion(buscar_codigo_administrador): # Listo
    if(buscar_codigo_administrador in DiccionarioAdministradores):
        return True
    else:
        return False

def SacarDatosAdministrador():
    texto = txtBox_codigo.get()  # Obtener el texto ingresado en el cuadro de texto
    if(BuscarAdministradorInicioSesion(texto) == True):
        VentanaInicio.destroy()
        MenuPrincipal(True)
    else:
        labelError.config(text="El codigo de administrador no existe")

def BuscarPropietarioInicioSesion(buscar_codigo_propietario): # Listo
    if(buscar_codigo_propietario in DiccionarioPropietarios):
        # Verifica si el codigo de propietario esta activo
        if(DiccionarioPropietarios[buscar_codigo_propietario]["Estado"] == '0'):  
            return False      
        return True # Ingresa al diccionario y retorna el sub_diccionario en base al codigo de propietario
    else:
        return False

def SacarDatosPropietario():
    texto = txtBox_codigo.get()  # Obtener el texto ingresado en el cuadro de texto
    if(BuscarPropietarioInicioSesion(texto) == True):
        VentanaInicio.destroy()
        MenuPrincipal()
    else:
        labelError.config(text="El codigo de propietario no existe o este no se encuentra activo")

VentanaInicial() # Iniciar la ventana de inicio de sesion

######################################################################################################################################################################################################################################################################################################################







