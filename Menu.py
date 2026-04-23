import tkinter as tk
from tkinter import font, PhotoImage, filedialog, messagebox
import pygame as pg


########################################################################################################################################################################################################################################################################

################################################### BACKEND ###################################################

################################################### CARGAR DATOS ###################################################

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

################################################### CARGAR CANCIONES, REPRODUCTOR E HISTORIAL DE CANCIONES ###################################################
pg.mixer.init() # Para iniciar el reproductor
DiccionarioCancionesCargadas = {}
Reproduciendo_Actualmente = {}
HistorialCanciones = {}
Diccionario_Pausado = {1: False}

def CargarCanciones(): 
    # Abre una ventana de selección de archivos y obtiene el archivo seleccionado
    archivo_seleccionado = filedialog.askopenfilename(title="Seleccionar Canciones",filetypes=[("Archivos de audio", "*.mp3;*.wav")])
    nombre_cancion = archivo_seleccionado.split("/")[-1]
    nombre_cancion = nombre_cancion.split(".")[0]
    print(nombre_cancion)
    if archivo_seleccionado:
        if(DiccionarioCancionesCargadas == {}):
            DiccionarioCancionesCargadas[0] = archivo_seleccionado
        else:
            for llave in range(5):
                if(llave not in DiccionarioCancionesCargadas and llave < 5):
                    DiccionarioCancionesCargadas[llave] = archivo_seleccionado
                    break

def Reproducir(): # Casi listo (Falta que reproduzca de forma automatica y que guarde el nombre de la cancion en el historial de canciones reproducidas para luego generar reportes)
    llave_cancion = 0
    if(Diccionario_Pausado[1] == True):
        pg.mixer.music.unpause()
    else:
        pg.mixer.music.load(DiccionarioCancionesCargadas[llave_cancion])
        Reproduciendo_Actualmente[1] = DiccionarioCancionesCargadas[llave_cancion]
        pg.mixer.music.play()
        #Diccionario_Pausado[1] = True

        pg.mixer.music.queue(DiccionarioCancionesCargadas[1])
        pg.mixer.music.queue(DiccionarioCancionesCargadas[2])      

def Sigueinte(): # Listo
    for llave in DiccionarioCancionesCargadas:
        llave_cancion = llave
        if(DiccionarioCancionesCargadas[llave_cancion] == Reproduciendo_Actualmente[1]):
            llave_cancion = llave_cancion + 1
            if(llave_cancion < len(DiccionarioCancionesCargadas)):
                pg.mixer.music.load(DiccionarioCancionesCargadas[llave_cancion])
                pg.mixer.music.play()
                Reproduciendo_Actualmente[1] = DiccionarioCancionesCargadas[llave_cancion]
                break

def Anterior(): # Listo
    for llave in DiccionarioCancionesCargadas:
        llave_cancion = llave
        if(DiccionarioCancionesCargadas[llave_cancion] == Reproduciendo_Actualmente[1]):
            llave_cancion = llave_cancion - 1
            if(llave_cancion >= 0):
                pg.mixer.music.load(DiccionarioCancionesCargadas[llave_cancion])
                pg.mixer.music.play()
                Reproduciendo_Actualmente[1] = DiccionarioCancionesCargadas[llave_cancion]
                break    

def Pausar(): # Creo que esta listo
    pg.mixer.music.pause()
    Diccionario_Pausado[1] = True


########################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE INSERCION **************

def InsertarCancion(): # Listo
    codigo_cancion = txtBox_codigo_cancion.get()
    codigo_artista = txtBox_codigo_artista.get()
    codigo_album = txtBox_codigo_album.get()
    codigo_genero = txtBox_codigo_genero.get()
    codigo_playlist = txtBox_codigo_playlist.get()
    nombre_cancion = txtBox_nombre.get()
    
    
    # Verifica que no exista otra cancion con el mismo codigo
    if(codigo_cancion in DiccionarioCanciones):
        labelResultadoSubVentana.config(text="No pueden haber dos canciones con el mismo codigo")
        return

    if(not codigo_artista in DiccionarioArtistas):
        labelResultadoSubVentana.config(text="No existe el codigo de artista")
        return
    
    if(not codigo_album in DiccionarioAlbums):
        labelResultadoSubVentana.config(text="No existe el codigo de album")
        return

    if(not codigo_genero in DiccionarioGeneros):
        labelResultadoSubVentana.config(text="No existe el codigo de genero")
        return

    if(not codigo_playlist in DiccionarioPlaylist):
        labelResultadoSubVentana.config(text="No existe el codigo de playlist")
        return


    sub_diccionario_artista = DiccionarioArtistas[codigo_artista] # Saca el subdiccionario de dependiendo del codigo del artista (en otras palabra, saca los datos relacionados del codigo del artista)
    
    if(not sub_diccionario_artista["CodGenero"] in DiccionarioGeneros):
        labelResultadoSubVentana.config(text="El codigo de genero ligado al artista no existe")
        return

    sub_diccionario_album = DiccionarioAlbums[codigo_album] # Saca el subdiccionario de dependiendo del codigo del album (en otras palabra, saca los datos relacionados del codigo del album)

    if(not sub_diccionario_album["CodArtista"] in DiccionarioArtistas):
        labelResultadoSubVentana.config(text="El codigo de artista ligado al album no existe")
        return
    
    if(not codigo_artista == sub_diccionario_album["CodArtista"]): # Revisa si el codigo de artista esta relacionado con el album
        labelResultadoSubVentana.config(text="El codigo de album no esta relacionado con el artista")
        return

    if(not codigo_genero == sub_diccionario_artista["CodGenero"]): # Revisa si el codigo de genero esta relacionado con el artista
        labelResultadoSubVentana.config(text="El codigo de artista no esta relacionado con el genero")
        return

    sub_diccionario_playlist = DiccionarioPlaylist[codigo_playlist] # Saca el subdiccionario de dependiendo del codigo de playlist (en otras palabra, saca los datos relacionados del codigo del playlist)

    if(not sub_diccionario_playlist["CodPropietario"] in DiccionarioPropietarios):
        labelResultadoSubVentana.config(text="El codigo de propietario ligado a la playlist no existe")
        return

    sub_diccionario_propietario = DiccionarioPropietarios[sub_diccionario_playlist["CodPropietario"]] 

    # Verifica si el codigo de propietario esta activo
    if(sub_diccionario_propietario["Estado"] == '0'):  
        labelResultadoSubVentana.config(text="El propietario no se encuentra activo")
        return

    DiccionarioCanciones[codigo_cancion] = {"Nombre:": nombre_cancion, "CodArtista":codigo_artista, "CodAlbum":codigo_album, "CodGenero":codigo_genero, "CodPlaylist":codigo_playlist}
    labelResultadoSubVentana.config(text=DiccionarioCanciones)

def InsertarArtista(): # Listo
    codigo_artista = txtBox_codigo_artista.get()
    codigo_genero = txtBox_codigo_genero.get()
    nombre_artista = txtBox_nombre.get()
    # Verificar que el codigo no este repetido
    if(codigo_artista in DiccionarioArtistas):
        labelResultadoSubVentana.config(text="No pueden existir dos artistas con el mismo codigo")
        return

    # Verifica si el codigo de genero existe y en caso de que sea verdadero añade el artista a la lista
    if(not codigo_genero in DiccionarioGeneros):
        labelResultadoSubVentana.config(text="El código de genero no existe")
        return   
        
    DiccionarioArtistas[codigo_artista] = {"Nombre:": nombre_artista, "CodGenero":codigo_genero}
    labelResultadoSubVentana.config(text=DiccionarioArtistas)

def InsertarAlbum(): # Listo
    codigo_artista = txtBox_codigo_artista.get()
    codigo_album = txtBox_codigo_album.get()
    nombre_album = txtBox_nombre.get()
    # For para validar que no exista otro album con el mismo codigo
    if(codigo_album in DiccionarioAlbums):
        labelResultadoSubVentana.config(text="No pueden haber dos albumes con el mismo codigo")
        return 
    
    # Verifica si el codigo de artista existe
    if(not codigo_artista in DiccionarioArtistas):
        labelResultadoSubVentana.config(text="El codigo de artista no existe")
        return 

    # Verifica si el codigo de genero ligado al artista existe
    sub_diccionario_artista = DiccionarioArtistas[codigo_artista]

    if(not sub_diccionario_artista["CodGenero"] in DiccionarioGeneros):
        labelResultadoSubVentana.config(text="El codigo de genero ligado al artista no existe")
        return 

    DiccionarioAlbums[codigo_album] = {"Nombre:": nombre_album, "CodArtista":codigo_artista}
    labelResultadoSubVentana.config(text=DiccionarioAlbums)

def InsertarPropietario(): # Listo
    codigo_propietario = txtBox_codigo_propietario.get()
    nombre_propietario = txtBox_nombre.get()
    nummembresia = txtBox_nummembresia.get()
    estado = txtBox_estado.get()

    existe = False
    if(codigo_propietario in DiccionarioPropietarios):
        labelResultadoSubVentana.config(text="No pueden existir dos propietarios con el mismo código")
        return 
    for llave in DiccionarioPropietarios:
        sub_diccionario = DiccionarioPropietarios[llave]
        if(nummembresia in sub_diccionario["NumMembresia"]):
            existe = True
    if(existe == True):
        labelResultadoSubVentana.config(text="El numero de membresia esta repetido")
        return
    if(estado == '0' or estado == '1'):
        DiccionarioPropietarios[codigo_propietario] = {"Nombre:": nombre_propietario, "NumMembresia":nummembresia, "Estado":estado}
        labelResultadoSubVentana.config(text=DiccionarioPropietarios)
        return DiccionarioPropietarios
    labelResultadoSubVentana.config(text="El estado no es valido")

def InsertarPlayList(): # Listo
    codigo_propietario = txtBox_codigo_propietario.get()
    codigo_playlist = txtBox_codigo_playlist.get()
    nombre_playlist = txtBox_nombre.get()
    # For para validar que no exista otra playlist con el mismo codigo
    if(codigo_playlist in DiccionarioPlaylist):
        labelResultadoSubVentana.config(text="No pueden existir dos playlist con el mismo código")
        return 
    
    # Verifica si el codigo de propietario existe y en caso de que sea verdadero añade la playlist a la lista
    if(not codigo_propietario in DiccionarioPropietarios):  
        labelResultadoSubVentana.config(text="El código de propietario no existe")
        return 
    
    sub_diccionario_propietario = DiccionarioPropietarios[codigo_propietario] 

    # Verifica si el codigo de propietario esta activo
    if(sub_diccionario_propietario["Estado"] == '0'): 
        labelResultadoSubVentana.config(text="El propietario no se encuentra activo") 
        return 

    DiccionarioPlaylist[codigo_playlist] = {"Nombre:": nombre_playlist, "CodPropietario":codigo_propietario}
    labelResultadoSubVentana.config(text=DiccionarioPlaylist)

def InsertarGenero(): # Listo
    codigo_genero = txtBox_codigo_genero.get()
    nombre_genero = txtBox_nombre.get()
    if(codigo_genero in DiccionarioGeneros):
        labelResultadoSubVentana.config(text="No pueden existir dos generos con el mismo codigo")
        return 

    DiccionarioGeneros[codigo_genero] = nombre_genero 
    labelResultadoSubVentana.config(text=DiccionarioGeneros)

def InsertarAdministrador(): # Listo
    codigo_administrador = txtBox_codigo_administrador.get()
    nombre_administrador = txtBox_nombre.get()
    if(codigo_administrador in DiccionarioAdministradores):
        labelResultadoSubVentana.config(text="No pueden existir dos administradores con el mismo codigo")
        return 

    DiccionarioAdministradores[codigo_administrador] = nombre_administrador 
    labelResultadoSubVentana.config(text=DiccionarioAdministradores)

########################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE MODIFICACION **************

def ModificarCancion(): # Listo
    codigo_cancion = txtBox_codigo_cancion.get()
    codigo_artista = txtBox_codigo_artista.get()
    codigo_album = txtBox_codigo_album.get()
    codigo_genero = txtBox_codigo_genero.get()
    codigo_playlist = txtBox_codigo_playlist.get()
    nombre_cancion = txtBox_nombre.get()
    
    
    if(codigo_cancion in DiccionarioCanciones): # Revisa si el codigo de cancion existe
        if(codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
            if(codigo_album in DiccionarioAlbums): # Revisa si el codigo de album existe
                if(codigo_genero in DiccionarioGeneros): # Revisa si el codigo de genero existe
                    if(codigo_playlist in DiccionarioPlaylist): # Revisa si el codigo de playlist existe
                        sub_diccionario_artista = DiccionarioArtistas[codigo_artista]
                        if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                            if(sub_diccionario_artista["CodGenero"] == codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                                sub_diccionario_album = DiccionarioAlbums[codigo_album]
                                if(sub_diccionario_album["CodArtista"] == codigo_artista): # Revisa si el album que se ingreso esta relacionado con el artista que se ingreso
                                    sub_diccionario_playlist = DiccionarioPlaylist[codigo_playlist]
                                    if(sub_diccionario_playlist["CodPropietario"] in DiccionarioPropietarios): # Verificar si el codigo de propietario ligado a la playlist existe 
                                        sub_diccionario_cancion = DiccionarioCanciones[codigo_cancion]
                                        if(sub_diccionario_cancion["CodArtista"] == codigo_artista and sub_diccionario_cancion["CodAlbum"] == codigo_album and sub_diccionario_cancion["CodGenero"] == codigo_genero and sub_diccionario_cancion["CodPlaylist"] == codigo_playlist): # Verifica que todos los codigos esten relacionados con la cancion
                                            sub_diccionario_cancion["Nombre:"] = nombre_cancion
                                            labelResultadoSubVentana.config(text="El nombre de la cancion se ha modificado correctamente")
                                        else:
                                            labelResultadoSubVentana.config(text="Todos los codigos ingresados existen, nada mas verifique que todos esten relacionado con el codigo de cancion")
                                    else:
                                        labelResultadoSubVentana.config(text="El codigo de propietario ligado a la playlist no existe")
                                else:
                                    labelResultadoSubVentana.config(text="El codigo de artista no esta relacionado con el codigo de album")
                            else:
                                labelResultadoSubVentana.config(text="El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos")
                        else:
                            labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
                    else:
                        labelResultadoSubVentana.config(text="El codigo de playlist no existe")
                else:
                    labelResultadoSubVentana.config(text="El codigo de genero no existe")
            else:
                labelResultadoSubVentana.config(text="El codigo de album no existe")
        else:
            labelResultadoSubVentana.config(text="El codigo de artista no existe")   
    else:
        labelResultadoSubVentana.config(text="El codigo de cancion no existe") 

def ModificarArtista(): # Listo
    codigo_artista = txtBox_codigo_artista.get()
    codigo_genero = txtBox_codigo_genero.get()
    nombre_artista = txtBox_nombre.get()

    if(codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
        if(codigo_genero in DiccionarioGeneros): # Revisa si el codigo de genero existe
            sub_diccionario_artista = DiccionarioArtistas[codigo_artista]
            if(sub_diccionario_artista["CodGenero"] == codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                    sub_diccionario_artista["Nombre:"] = nombre_artista
                    labelResultadoSubVentana.config(text="El nombre del artista se ha modificado correctamente") 
                else:
                    labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe") 
            else:
                labelResultadoSubVentana.config(text="El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos") 
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de genero") 
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de artista")   

def ModificarAlbum(): # Listo
    codigo_artista = txtBox_codigo_artista.get()
    codigo_album = txtBox_codigo_album.get()
    nombre_album = txtBox_nombre.get()
    
    if(codigo_album in DiccionarioAlbums): # Revisa si el codigo de album existe
        if(codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
            sub_diccionario_artista = DiccionarioArtistas[codigo_artista]
            if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                sub_diccionario_album = DiccionarioAlbums[codigo_album]
                if(sub_diccionario_album["CodArtista"] == codigo_artista): # Revisa si el album que se ingreso esta relacionado con el artista que se ingreso
                    sub_diccionario_album["Nombre:"] = nombre_album
                    labelResultadoSubVentana.config(text="El nombre del album se ha modificado correctamente")
                else:
                    labelResultadoSubVentana.config(text="El codigo de artista no esta relacionado con el codigo de album")
            else:
                labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de artista")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de album")

def ModificarPropietario(): # Listo
    codigo_propietario = txtBox_codigo_propietario.get()
    nombre_propietario = txtBox_nombre.get()
    
    if(codigo_propietario in DiccionarioPropietarios):
        sub_diccionario_propietario = DiccionarioPropietarios[codigo_propietario] # Ingresa al diccionario y retorna el sub_diccionario en base al codigo de propietario
        sub_diccionario_propietario["Nombre:"] = nombre_propietario 
        labelResultadoSubVentana.config(text="El nombre del propietario se ha modificado correctamente")
    else:
        labelResultadoSubVentana.config(text="El codigo de propietario no existe")

def ModificarPlayList(): # Listo
    codigo_propietario = txtBox_codigo_propietario.get()
    codigo_playlist = txtBox_codigo_playlist.get()
    nombre_playlist = txtBox_nombre.get()
    
    if(codigo_playlist in DiccionarioPlaylist):
        if(codigo_propietario in DiccionarioPropietarios):
            sub_diccionario_playlist = DiccionarioPlaylist[codigo_playlist]
            if(sub_diccionario_playlist["CodPropietario"] == codigo_propietario): # Verificar si esta validacion es correcta
                sub_diccionario_playlist["Nombre:"] = nombre_playlist
                labelResultadoSubVentana.config(text="El nombre de la playlist se ha modificado correctamente")
            else:
                labelResultadoSubVentana.config(text="El codigo de propietario no esta relacionado con el codigo de playlist")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de propietario")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de playlist")

def ModificarGenero(): # Listo
    codigo_genero = txtBox_codigo_genero.get()
    nombre_genero = txtBox_nombre.get()

    if(codigo_genero in DiccionarioGeneros):
        DiccionarioGeneros.update({codigo_genero: nombre_genero})
        labelResultadoSubVentana.config(text="El nombre del genero se ha modificado correctamente")
    else:
        labelResultadoSubVentana.config(text="El codigo de genero no existe")

def ModificarAdministrador(): # Listo
    codigo_administrador = txtBox_codigo_administrador.get()
    nombre_administrador = txtBox_nombre.get()

    if(codigo_administrador in DiccionarioAdministradores):
        DiccionarioAdministradores.update({codigo_administrador: nombre_administrador})
        labelResultadoSubVentana.config(text="El nombre del administrador se ha modificado correctamente")
    else:
        labelResultadoSubVentana.config(text="El codigo de administrador no existe")

########################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE BUSQUEDA **************  

def BuscarCancion(): # Listo
    buscar_codigo_cancion = txtBox_codigo_cancion.get()
    buscar_codigo_artista = txtBox_codigo_artista.get()
    buscar_codigo_album = txtBox_codigo_album.get()
    buscar_codigo_genero = txtBox_codigo_genero.get()
    buscar_codigo_playlist = txtBox_codigo_playlist.get()
    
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
                                        labelResultadoSubVentana.config(text=DiccionarioCanciones[buscar_codigo_cancion])
                                    else:
                                        labelResultadoSubVentana.config(text="El codigo de propietario ligado a la playlist no existe")
                                else:
                                    labelResultadoSubVentana.config(text="El codigo de artista no esta relacionado con el codigo de album")
                            else:
                                labelResultadoSubVentana.config(text="El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos")
                        else:
                            labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
                    else:
                        labelResultadoSubVentana.config(text="El codigo de playlist no existe")
                else:
                    labelResultadoSubVentana.config(text="El codigo de genero no existe")
            else:
                labelResultadoSubVentana.config(text="El codigo de album no existe")
        else:
            labelResultadoSubVentana.config(text="El codigo de artista no existe")
    else:
        labelResultadoSubVentana.config(text="El codigo de cancion no existe")

def BuscarArtista(): # Listo
    buscar_codigo_artista = txtBox_codigo_artista.get()
    buscar_codigo_genero = txtBox_codigo_genero.get()
    
    if(buscar_codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
        if(buscar_codigo_genero in DiccionarioGeneros): # Revisa si el codigo de genero existe
            sub_diccionario_artista = DiccionarioArtistas[buscar_codigo_artista]
            if(sub_diccionario_artista["CodGenero"] == buscar_codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                    labelResultadoSubVentana.config(text=DiccionarioArtistas[buscar_codigo_artista])
                else:
                    labelResultadoSubVentana.config(text="El codigo de cancion no existe")
            else:
                labelResultadoSubVentana.config(text="El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de genero")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de artista")

def BuscarAlbum(): # Listo
    buscar_codigo_artista = txtBox_codigo_artista.get()
    buscar_codigo_album = txtBox_codigo_album.get()
    if(buscar_codigo_album in DiccionarioAlbums): # Revisa si el codigo de album existe
        if(buscar_codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
            sub_diccionario_artista = DiccionarioArtistas[buscar_codigo_artista]
            if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                sub_diccionario_album = DiccionarioAlbums[buscar_codigo_album]
                if(sub_diccionario_album["CodArtista"] == buscar_codigo_artista): # Revisa si el album que se ingreso esta relacionado con el artista que se ingreso
                    labelResultadoSubVentana.config(text=DiccionarioAlbums[buscar_codigo_album])
                else:
                    labelResultadoSubVentana.config(text="El codigo de artista no esta relacionado con el codigo de album")
            else:
                labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de artista")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de album")

def BuscarPropietario(): # Listo
    buscar_codigo_propietario = txtBox_codigo_propietario.get()
    if(buscar_codigo_propietario in DiccionarioPropietarios):
        labelResultadoSubVentana.config(text=DiccionarioPropietarios[buscar_codigo_propietario])
    else:
        labelResultadoSubVentana.config(text="El codigo de propietario no existe")

def BuscarPlayList(): # Listo 
    buscar_codigo_playlist = txtBox_codigo_playlist.get()
    buscar_codigo_propietario = txtBox_codigo_propietario.get()
    if(buscar_codigo_playlist in DiccionarioPlaylist):
        if(buscar_codigo_propietario in DiccionarioPropietarios):
            sub_diccionario_playlist = DiccionarioPlaylist[buscar_codigo_playlist]
            if(sub_diccionario_playlist["CodPropietario"] == buscar_codigo_propietario): # Verificar si esta validacion es correcta
                labelResultadoSubVentana.config(text=DiccionarioPlaylist[buscar_codigo_playlist])
            else:
                labelResultadoSubVentana.config(text="El codigo de propietario no esta relacionado con el codigo de playlist")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de propietario")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de playlist")

def BuscarGenero(): # Listo
    buscar_codigo_genero = txtBox_codigo_genero.get()
    if(buscar_codigo_genero in DiccionarioGeneros):
        labelResultadoSubVentana.config(text=DiccionarioGeneros[buscar_codigo_genero])
    else:
        labelResultadoSubVentana.config(text="El codigo de genero no existe")

def BuscarAdministrador(): # Listo
    buscar_codigo_administrador = txtBox_codigo_administrador.get()
    if(buscar_codigo_administrador in DiccionarioAdministradores):
        labelResultadoSubVentana.config(text=DiccionarioAdministradores[buscar_codigo_administrador])
    else:
        labelResultadoSubVentana.config(text="El codigo de administrador no existe")

######################################################################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE ELIMINACION **************
# IMPORTANTE: SI SE BORRA UN PROPIETARIO O UN GENERO SE VA A ELIMINAR TODO LO RELACIONADO Y AL MOMENTO DE ELIMINAR
# OTRA COSA RELACIONADA CON LO MENCIONADO ANTERIORMENTE NO SE VA A PODER PORQUE YA NO AV A EXISTIR

def EliminarCancion(): # Listo
    codigo_cancion = txtBox_codigo_cancion.get()
    codigo_artista = txtBox_codigo_artista.get()
    codigo_album = txtBox_codigo_album.get()
    codigo_genero = txtBox_codigo_genero.get()
    codigo_playlist = txtBox_codigo_playlist.get()

    if(codigo_cancion in DiccionarioCanciones): # Revisa si el codigo de cancion existe
        if(codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
            if(codigo_album in DiccionarioAlbums): # Revisa si el codigo de album existe
                if(codigo_genero in DiccionarioGeneros): # Revisa si el codigo de genero existe
                    if(codigo_playlist in DiccionarioPlaylist): # Revisa si el codigo de playlist existe
                        sub_diccionario_artista = DiccionarioArtistas[codigo_artista]
                        if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                            if(sub_diccionario_artista["CodGenero"] == codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                                sub_diccionario_album = DiccionarioAlbums[codigo_album]
                                if(sub_diccionario_album["CodArtista"] == codigo_artista): # Revisa si el album que se ingreso esta relacionado con el artista que se ingreso
                                    sub_diccionario_playlist = DiccionarioPlaylist[codigo_playlist]
                                    if(sub_diccionario_playlist["CodPropietario"] in DiccionarioPropietarios): # Verificar si el codigo de propietario ligado a la playlist existe 
                                        sub_diccionario_cancion = DiccionarioCanciones[codigo_cancion]
                                        if(sub_diccionario_cancion["CodArtista"] == codigo_artista and sub_diccionario_cancion["CodAlbum"] == codigo_album and sub_diccionario_cancion["CodGenero"] == codigo_genero and sub_diccionario_cancion["CodPlaylist"] == codigo_playlist): # Verifica que todos los codigos esten relacionados con la cancion
                                            del DiccionarioCanciones[codigo_cancion]
                                            labelResultadoSubVentana.config(text="La cancion se ha eliminado correctamente")
                                        else:
                                            labelResultadoSubVentana.config(text="Todos los codigos ingresados existen, nada mas verifique que todos esten relacionado con el codigo de cancion")
                                    else:
                                        labelResultadoSubVentana.config(text="El codigo de propietario ligado a la playlist no existe")
                                else:
                                    labelResultadoSubVentana.config(text="El codigo de artista no esta relacionado con el codigo de album")
                            else:
                                labelResultadoSubVentana.config(text="El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos")
                        else:
                            labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
                    else:
                        labelResultadoSubVentana.config(text="El codigo de playlist no existe")
                else:
                    labelResultadoSubVentana.config(text="El codigo de genero no existe")
            else:
                labelResultadoSubVentana.config(text="El codigo de album no existe")
        else:
            labelResultadoSubVentana.config(text="El codigo de artista no existe")
    else:
        labelResultadoSubVentana.config(text="El codigo de cancion no existe")

def EliminarArtista(): # Listo
    codigo_artista = txtBox_codigo_artista.get()
    Diccionario_Claves_Eliminar = {}

    if(codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
        codigo_genero = DiccionarioArtistas[codigo_artista]["CodGenero"]
        if(codigo_genero in DiccionarioGeneros): # Revisa si el codigo de genero existe
            sub_diccionario_artista = DiccionarioArtistas[codigo_artista]
            if(sub_diccionario_artista["CodGenero"] == codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe

                    #Eliminar Canciones y albumes
                    # I Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas (Claves de las albumes a eliminar)
                    for llave in DiccionarioAlbums:
                        sub_diccionario_album = DiccionarioAlbums[llave]
                        if(sub_diccionario_album["CodArtista"] == codigo_artista):
                            Diccionario_Claves_Eliminar[llave] = ""

                    # II Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas (Claves de las canciones a eliminar) 
                    for llave in DiccionarioCanciones:
                        sub_diccionario_cancion = DiccionarioCanciones[llave]
                        if(sub_diccionario_cancion["CodArtista"] == codigo_artista or sub_diccionario_cancion["CodAlbum"] in Diccionario_Claves_Eliminar):
                            Diccionario_Claves_Eliminar[llave] = ""

                    # III Parte, borrar las claves del diccionario principal (Borra las playlist y las canciones)
                    for llave in Diccionario_Claves_Eliminar:
                        if(llave in DiccionarioAlbums):
                            del DiccionarioAlbums[llave]

                        if(llave in DiccionarioCanciones):
                            del DiccionarioCanciones[llave]

                    del DiccionarioArtistas[codigo_artista]
                    labelResultadoSubVentana.config(text="El artista se ha eliminado correctamente")
                else:
                    labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
            else:
                labelResultadoSubVentana.config(text="El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de genero")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de artista")   

def EliminarAlbum(): # Listo
    codigo_album = txtBox_codigo_album.get()
    Diccionario_Claves_Eliminar = {}

    if(codigo_album in DiccionarioAlbums): # Revisa si el codigo de album existe
        codigo_artista = DiccionarioAlbums[codigo_album]["CodArtista"]
        if(codigo_artista in DiccionarioArtistas): # Revisa si el codigo de artista existe
            sub_diccionario_artista = DiccionarioArtistas[codigo_artista]
            if(sub_diccionario_artista["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                sub_diccionario_album = DiccionarioAlbums[codigo_album]
                if(sub_diccionario_album["CodArtista"] == codigo_artista): # Revisa si el album que se ingreso esta relacionado con el artista que se ingreso
                    #Eliminar canciones
                    # I Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas
                    for llave in DiccionarioCanciones: 
                        sub_diccionario_cancion = DiccionarioCanciones[llave]
                        if(sub_diccionario_cancion["CodAlbum"] == codigo_album):
                            Diccionario_Claves_Eliminar[llave] = "" # Añade la clave de la cancion que hay que eliminar

                    # II Parte, borrar las claves del diccionario principal
                    for llave in Diccionario_Claves_Eliminar:
                        del DiccionarioCanciones[llave]


                    del DiccionarioAlbums[codigo_album]

                    labelResultadoSubVentana.config(text="El álbum se ha eliminado correctamente")
                else:
                    labelResultadoSubVentana.config(text="El codigo de artista no esta relacionado con el codigo de album")
            else:
                labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de artista")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de album") 

def EliminarPropietario(): # Listo
    codigo_propietario = txtBox_codigo_propietario.get()
    Diccionario_Claves_Eliminar = {}  
    if(codigo_propietario in DiccionarioPropietarios):

        #Eliminar Canciones y playlist
        # I Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas (Claves de las playlist a eliminar)
        for llave in DiccionarioPlaylist: 
            sub_diccionario_playlist = DiccionarioPlaylist[llave]
            if(sub_diccionario_playlist["CodPropietario"] == codigo_propietario):
                Diccionario_Claves_Eliminar[llave] = ""

        # II Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas (Claves de las canciones a eliminar) 
        for llave in DiccionarioCanciones:
            sub_diccionario_cancion = DiccionarioCanciones[llave]
            if(sub_diccionario_cancion["CodPlaylist"] in Diccionario_Claves_Eliminar):
                Diccionario_Claves_Eliminar[llave] = ""

        # III Parte, borrar las claves del diccionario principal (Borra las playlist y las canciones)
        for llave in Diccionario_Claves_Eliminar:
            if(llave in DiccionarioPlaylist):
                del DiccionarioPlaylist[llave]

            if(llave in DiccionarioCanciones):
                del DiccionarioCanciones[llave]


        del DiccionarioPropietarios[codigo_propietario]

        labelResultadoSubVentana.config(text="El propietario se ha eliminado correctamente")
    else:
        labelResultadoSubVentana.config(text="El codigo de propietario no existe")

def EliminarPlayList(): # Listo
    codigo_playlist = txtBox_codigo_playlist.get()
    codigo_propietario = txtBox_codigo_propietario.get()
    
    Diccionario_Claves_Eliminar = {}

    if(codigo_playlist in DiccionarioPlaylist):
        if(codigo_propietario in DiccionarioPropietarios):
            sub_diccionario_playlist = DiccionarioPlaylist[codigo_playlist]
            if(sub_diccionario_playlist["CodPropietario"] == codigo_propietario):
                #Eliminar canciones
                # I Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas
                for llave in DiccionarioCanciones: 
                    sub_diccionario_cancion = DiccionarioCanciones[llave]
                    if(sub_diccionario_cancion["CodPlaylist"] == codigo_playlist):
                        Diccionario_Claves_Eliminar[llave] = ""

                # II Parte, borrar las claves del diccionario principal
                for llave in Diccionario_Claves_Eliminar:
                    del DiccionarioCanciones[llave]

                del DiccionarioPlaylist[codigo_playlist] 
     
                labelResultadoSubVentana.config(text="La playlist se ha eliminado correctamente")

            else:
                labelResultadoSubVentana.config(text="El codigo de propietario no esta relacionado con el codigo de playlist")
        else:
            labelResultadoSubVentana.config(text="No existe el codigo de propietario")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de playlist")
     
def EliminarGenero(): # Listo
    codigo_genero = txtBox_codigo_genero.get()
    
    Diccionario_Claves_Eliminar = {}

    if(codigo_genero in DiccionarioGeneros):

        #Eliminar Canciones y albumes
        # I Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas (Claves de las artistas a eliminar)
        for llave in DiccionarioArtistas:
            sub_diccionario_artista = DiccionarioArtistas[llave]
            if(sub_diccionario_artista["CodGenero"] == codigo_genero):
                Diccionario_Claves_Eliminar[llave] = ""

        # II Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas (Claves de las albumes a eliminar) 
        for llave in DiccionarioAlbums:
            sub_diccionario_album = DiccionarioAlbums[llave]
            if(sub_diccionario_album["CodArtista"] in Diccionario_Claves_Eliminar):
                Diccionario_Claves_Eliminar[llave] = ""
        
        
        # III Parte, lo que hace es guardar las claves a eliminar, para luego eliminarlas (Claves de las canciones a eliminar) 
        for llave in DiccionarioCanciones:
            sub_diccionario_cancion = DiccionarioCanciones[llave]
            if(sub_diccionario_cancion["CodGenero"] == codigo_genero or sub_diccionario_cancion["CodAlbum"] in Diccionario_Claves_Eliminar):
                Diccionario_Claves_Eliminar[llave] = ""


        # IV Parte, borrar las claves del diccionario principal (Borra las playlist y las canciones)
        for llave in Diccionario_Claves_Eliminar:
            if(llave in DiccionarioAlbums):
                del DiccionarioAlbums[llave]

            if(llave in DiccionarioCanciones):
                del DiccionarioCanciones[llave]
            
            if(llave in DiccionarioArtistas):
                del DiccionarioArtistas[llave]

        del DiccionarioGeneros[codigo_genero]

        labelResultadoSubVentana.config(text="El genero se ha eliminado correctamente")
    else:
        labelResultadoSubVentana.config(text="El codigo de genero no existe")

def EliminarAdministrador(): # Listo
    codigo_administrador = txtBox_codigo_administrador.get()

    if(codigo_administrador in DiccionarioAdministradores):
        del DiccionarioAdministradores[codigo_administrador]
        labelResultadoSubVentana.config(text="El administrador se ha eliminado correctamente")
    else:
        labelResultadoSubVentana.config(text="El codigo de administrador no existe")

########################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE REPORTES **************

def ReportarCancion(): # Listo (Revisar validaciones)
    codigo_artista = txtBox_codigo_artista.get()
    codigo_genero = txtBox_codigo_genero.get()
    if(codigo_artista in DiccionarioArtistas):
        if(codigo_genero in DiccionarioGeneros):
            if(DiccionarioArtistas[codigo_artista]["CodGenero"] in DiccionarioGeneros): # Revisa si el codigo de genero ligado al artista existe
                if(DiccionarioArtistas[codigo_artista]["CodGenero"] == codigo_genero): # Revisa si el genero que se ingreso esta relacionado con el artista que se ingreso
                    fichero = open("reporte_cancion_genero_artista.txt", 'w')
                    fichero.write("\t Reporte de canciones de genero y artista:\n")
                    fichero.write("___________________________________________________________________________________\n")
                    for llave in DiccionarioCanciones:
                        if(DiccionarioCanciones[llave]["CodGenero"] == codigo_genero and DiccionarioCanciones[llave]["CodArtista"] == codigo_artista):
                            linea = ["\tCodigo de cancion: ", llave, "\n\tNombre del cancion: ", DiccionarioCanciones[llave]["Nombre:"], "\n"]
                            linea_texto = " ".join(linea)
                            fichero.write(linea_texto)
                            fichero.write("___________________________________________________________________________________\n")
                    fichero.close()
                    labelResultadoSubVentana.config(text="Reporte generado de forma exitosa")
                else:
                    labelResultadoSubVentana.config(text="El codigo de genero ingresado del artista no es el mismo que el codigo de genero que tiene el artista en la base de datos")
            else:
                labelResultadoSubVentana.config(text="El codigo de genero ligado con el artista no existe")
        else:
            labelResultadoSubVentana.config(text="El codigo de genero no existe")
    else:
        labelResultadoSubVentana.config(text="El codigo de artista no existe")

def ReportarArtista(): # Listo
    codigo_genero = txtBox_codigo_genero.get()
    if(codigo_genero in DiccionarioGeneros):
        fichero = open("reporte_artista_genero.txt", 'w')
        fichero.write("\t Reporte de artistas de genero\n")
        fichero.write("___________________________________________________________________________________\n")
        for llave in DiccionarioArtistas:
            if(DiccionarioArtistas[llave]["CodGenero"] == codigo_genero):
                linea = ["\tCodigo de artista: ", llave, "\n\tNombre del artista: ", DiccionarioArtistas[llave]["Nombre:"], "\n"]
                linea_texto = " ".join(linea)
                fichero.write(linea_texto)
                fichero.write("___________________________________________________________________________________\n")
        fichero.close()
        labelResultadoSubVentana.config(text="Reporte generado de manera exitosa")
    else:
        labelResultadoSubVentana.config(text="El codigo de genero no existe")

def ReportarAlbum(): # Listo
    codigo_artista = txtBox_codigo_artista.get()
    if(codigo_artista in DiccionarioArtistas):
        fichero = open("reporte_album_artista.txt", 'w')
        fichero.write("\t Reporte de albums de artista\n")
        fichero.write("___________________________________________________________________________________\n")
        for llave in DiccionarioAlbums:
            if(DiccionarioAlbums[llave]["CodArtista"] == codigo_artista):
                linea = ["\tCodigo de album: ", llave, "\n\tNombre del album: ", DiccionarioAlbums[llave]["Nombre:"], "\n"]
                linea_texto = " ".join(linea)
                fichero.write(linea_texto)
                fichero.write("___________________________________________________________________________________\n")
        fichero.close()
        labelResultadoSubVentana.config(text="Reporte generado de manera exitosa")     
    else:
        labelResultadoSubVentana.config(text="El codigo de artista no existe")

def ReportarPropietario(): # Listo
    fichero = open("reporte_propietarios.txt", 'w')
    fichero.write("\t Reporte de propietarios\n")
    fichero.write("___________________________________________________________________________________\n")
    for llave in DiccionarioPropietarios:
        linea = ["\tCodigo de propietario:", llave, "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        linea = ["\tNombre de la propietario:", DiccionarioPropietarios[llave]["Nombre:"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        linea = ["\tNumero de membresia del propietario:", DiccionarioPropietarios[llave]["NumMembresia"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        linea = ["\tEstado de membresia:", DiccionarioPropietarios[llave]["Estado"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarPlayList(): # Listo
    codigo_propietario = txtBox_codigo_propietario.get()
    if(codigo_propietario in DiccionarioPropietarios):
        fichero = open("reporte_playlist_propietario.txt", 'w')
        fichero.write("\t Reporte de playlists de propietario\n")
        fichero.write("___________________________________________________________________________________\n")
        for llave in DiccionarioPlaylist:
            if(DiccionarioPlaylist[llave]["CodPropietario"] == codigo_propietario):
                linea = ["\tCodigo de playlist: ", llave, "\n\tNombre de la playlist: ", DiccionarioPlaylist[llave]["Nombre:"], "\n"]
                linea_texto = " ".join(linea)
                fichero.write(linea_texto)
                fichero.write("___________________________________________________________________________________\n")
        fichero.close()
        labelResultadoSubVentana.config(text="Reporte generado de manera exitosa")
    else:
        labelResultadoSubVentana.config(text="No existe el codigo de propietario")

def ReportarGenero(): # Listo
    fichero = open("reporte_generos.txt", 'w')
    fichero.write("\t Reporte de generos\n")
    fichero.write("___________________________________________________________________________________\n")
    for llave in DiccionarioGeneros:
        linea = ["\tCodigo de genero:", llave, "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        linea = ["\tNombre del genero:", DiccionarioGeneros[llave], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarCancionMasReproducida(): # Listo
    mayor = 0
    canciones_mas_reproducidas = {}

    for llave in HistorialCanciones:
        if(HistorialCanciones[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            canciones_mas_reproducidas[llave] = HistorialCanciones[llave]
        elif(HistorialCanciones[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            canciones_mas_reproducidas = {}
            canciones_mas_reproducidas[llave] = HistorialCanciones[llave]
            mayor = HistorialCanciones[llave]
    fichero = open("reporte_cancion_mas_reproducida.txt", 'w')
    fichero.write("\tReporte de cancion mas reproducida\n")
    for llave in canciones_mas_reproducidas:
        fichero.write("___________________________________________________________________________________\n")
        linea = linea = ["\tCodigo de cancion: ", llave, "\n\tNombre del cancion: ", DiccionarioCanciones[llave]["Nombre:"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarArtistaMasCanciones(): # Listo (Hacer pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    mayor = 0
    artistas_cantidad_canciones = {}
    artistas_con_mas_canciones = {}

    # Metodo para guardar la cantidad de canciones que tiene cada artista
    for llave_artista in DiccionarioArtistas:
        for llave_cancion in DiccionarioCanciones:
            if(DiccionarioCanciones[llave_cancion]["CodArtista"] == llave_artista):
                if(llave_artista in artistas_cantidad_canciones):
                    artistas_cantidad_canciones[llave_artista] += 1
                else:
                    artistas_cantidad_canciones[llave_artista] = 1

    # Metodo para sacar el artista con mas canciones
    for llave in artistas_cantidad_canciones:
        if(artistas_cantidad_canciones[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            artistas_con_mas_canciones[llave] = artistas_cantidad_canciones[llave]
        elif(artistas_cantidad_canciones[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            artistas_con_mas_canciones = {}
            artistas_con_mas_canciones[llave] = artistas_cantidad_canciones[llave]
            mayor = artistas_cantidad_canciones[llave]

    fichero = open("reporte_artista_mas_canciones.txt", 'w')
    fichero.write("\tReporte de artista mas canciones\n")
    for llave in artistas_con_mas_canciones:
        fichero.write("___________________________________________________________________________________\n")
        linea = ["\tCodigo del artista: ", llave, "\n", "\n\t Cantidad de canciones: ", str(artistas_con_mas_canciones[llave]), "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')
    
def ReportarAlbumMasCanciones(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    mayor = 0
    albums_cantidad_canciones = {}
    albums_con_mas_canciones = {}

    # Metodo para guardar la cantidad de canciones que tiene cada artista
    for llave_album in DiccionarioAlbums:
        for llave_cancion in DiccionarioCanciones:
            if(DiccionarioCanciones[llave_cancion]["CodAlbum"] == llave_album):
                if(llave_album in albums_cantidad_canciones):
                    albums_cantidad_canciones[llave_album] += 1
                else:
                    albums_cantidad_canciones[llave_album] = 1

    # Metodo para sacar el artista con mas canciones
    for llave in albums_cantidad_canciones:
        if(albums_cantidad_canciones[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            albums_con_mas_canciones[llave] = albums_cantidad_canciones[llave]
        elif(albums_cantidad_canciones[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            albums_con_mas_canciones = {}
            albums_con_mas_canciones[llave] = albums_cantidad_canciones[llave]
            mayor = albums_cantidad_canciones[llave]

    fichero = open("reporte_album_mas_canciones.txt", 'w')
    fichero.write("\tReporte de album mas canciones\n")
    for llave in albums_con_mas_canciones:
        fichero.write("___________________________________________________________________________________\n")
        linea = ["\tCodigo de album: ", llave, "\n", "\n\t Cantidad de canciones: ", str(albums_con_mas_canciones[llave]), "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info') 

def ReportarGeneroMasReproducido(): # Listo (Hacer pruebas)
    mayor = 0
    canciones_mas_reproducidas = {}

    for llave in HistorialCanciones:
        if(HistorialCanciones[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            canciones_mas_reproducidas[llave] = HistorialCanciones[llave]
        elif(HistorialCanciones[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            canciones_mas_reproducidas = {}
            canciones_mas_reproducidas[llave] = HistorialCanciones[llave]
            mayor = HistorialCanciones[llave]

    fichero = open("reporte_genero_mas_reproducido.txt", 'w')
    fichero.write("\tReporte de genero mas reproducido\n")
    for llave in canciones_mas_reproducidas:
        codigo_genero = DiccionarioCanciones[llave]["CodGenero"]
        fichero.write("___________________________________________________________________________________\n")
        linea = linea = ["\tCodigo de genero: ", codigo_genero, "\n\tNombre del genero: ", DiccionarioGeneros[codigo_genero], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()

    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarPropietarioMasPlaylist(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    mayor = 0
    propietarios_cantidad_playlist = {}
    propietarios_con_mas_playlist = {}

    # Metodo para guardar la cantidad de canciones que tiene cada artista
    for llave_propietario in DiccionarioPropietarios:
        for llave_playlist in DiccionarioPlaylist:
            if(DiccionarioPlaylist[llave_playlist]["CodPropietario"] == llave_propietario):
                if(llave_propietario in propietarios_cantidad_playlist):
                    propietarios_cantidad_playlist[llave_propietario] += 1
                else:
                    propietarios_cantidad_playlist[llave_propietario] = 1

    # Metodo para sacar el artista con mas canciones
    for llave in propietarios_cantidad_playlist:
        if(propietarios_cantidad_playlist[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            propietarios_con_mas_playlist[llave] = propietarios_cantidad_playlist[llave]
        elif(propietarios_cantidad_playlist[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            propietarios_con_mas_playlist = {}
            propietarios_con_mas_playlist[llave] = propietarios_cantidad_playlist[llave]
            mayor = propietarios_cantidad_playlist[llave]

    fichero = open("reporte_propietario_mas_playlist.txt", 'w')
    fichero.write("\tReporte de propietario mas playlist\n")
    for llave in propietarios_con_mas_playlist:
        fichero.write("___________________________________________________________________________________\n")
        linea = ["\tCodigo de propietario: ", llave, "\n", "\n\t Cantidad de playlist: ", str(propietarios_con_mas_playlist[llave]), "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info') 

def ReportarAlbumMasReproducido(): # Listo (Hacer Pruebas)
    mayor = 0
    canciones_mas_reproducidas = {}

    for llave in HistorialCanciones:
        if(HistorialCanciones[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            canciones_mas_reproducidas[llave] = HistorialCanciones[llave]
        elif(HistorialCanciones[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            canciones_mas_reproducidas = {}
            canciones_mas_reproducidas[llave] = HistorialCanciones[llave]
            mayor = HistorialCanciones[llave]

    fichero = open("reporte_album_mas_reproducido.txt", 'w')
    fichero.write("\tReporte de album mas reproducido\n")
    for llave in canciones_mas_reproducidas:
        codigo_album = DiccionarioCanciones[llave]["CodAlbum"]
        fichero.write("___________________________________________________________________________________\n")
        linea = linea = ["\tCodigo de album: ", codigo_album, "\n\tNombre del album: ", DiccionarioAlbums[codigo_album]["Nombre:"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')
    
def ReportarPlaylistMasCanciones(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES DE CANCIONES (BUSCACANCIONES)
    mayor = 0
    playlist_cantidad_canciones = {}
    playlist_con_mas_canciones = {}

    # Metodo para guardar la cantidad de canciones que tiene cada artista
    for llave_playlist in DiccionarioPlaylist:
        for llave_cancion in DiccionarioCanciones:
            if(DiccionarioCanciones[llave_cancion]["CodPlaylist"] == llave_playlist):
                if(llave_playlist in playlist_cantidad_canciones):
                    playlist_cantidad_canciones[llave_playlist] += 1
                else:
                    playlist_cantidad_canciones[llave_playlist] = 1

    # Metodo para sacar el artista con mas canciones
    for llave in playlist_cantidad_canciones:
        if(playlist_cantidad_canciones[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            playlist_con_mas_canciones[llave] = playlist_cantidad_canciones[llave]
        elif(playlist_cantidad_canciones[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            playlist_con_mas_canciones = {}
            playlist_con_mas_canciones[llave] = playlist_cantidad_canciones[llave]
            mayor = playlist_cantidad_canciones[llave]

    fichero = open("reporte_playlist_mas_canciones.txt", 'w')
    fichero.write("\tReporte de playlist mas canciones\n")
    for llave in playlist_con_mas_canciones:
        fichero.write("___________________________________________________________________________________\n")
        linea = ["\tCodigo del playlist: ", llave, "\n", "\n\t Cantidad de canciones: ", str(playlist_con_mas_canciones[llave]), "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarGeneroMasArtistas(): # # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES 
    mayor = 0
    genero_cantidad_canciones = {}
    genero_con_mas_canciones = {}

    # Metodo para guardar la cantidad de canciones que tiene cada artista
    for llave_genero in DiccionarioGeneros:
        for llave_artista in DiccionarioArtistas:
            if(DiccionarioArtistas[llave_artista]["CodGenero"] == llave_genero):
                if(llave_genero in genero_cantidad_canciones):
                    genero_cantidad_canciones[llave_genero] += 1
                else:
                    genero_cantidad_canciones[llave_genero] = 1

    # Metodo para sacar el artista con mas canciones
    for llave in genero_cantidad_canciones:
        if(genero_cantidad_canciones[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            genero_con_mas_canciones[llave] = genero_cantidad_canciones[llave]
        elif(genero_cantidad_canciones[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            genero_con_mas_canciones = {}
            genero_con_mas_canciones[llave] = genero_cantidad_canciones[llave]
            mayor = genero_cantidad_canciones[llave]

    fichero = open("reporte_genero_mas_artistas.txt", 'w')
    fichero.write("\tReporte de genero mas artistas\n")
    for llave in genero_con_mas_canciones:
        fichero.write("___________________________________________________________________________________\n")
        linea = ["\tCodigo del genero: ", llave, "\n", "\n\t Cantidad de artistas: ", str(genero_con_mas_canciones[llave]), "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarGeneroMasAlbumes(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    mayor = 0
    genero_cantidad_albumes = {}
    genero_con_mas_albumes = {}

    # Metodo para guardar la cantidad de canciones que tiene cada artista
    for llave_genero in DiccionarioGeneros:
        for llave_artista in DiccionarioArtistas:
            if(DiccionarioArtistas[llave_artista]["CodGenero"] == llave_genero):
                for llave_album in DiccionarioAlbums:
                    if(DiccionarioAlbums[llave_album]["CodArtista"] == llave_artista):
                        if(llave_genero in genero_cantidad_albumes):
                            genero_cantidad_albumes[llave_genero] += 1
                        else:
                            genero_cantidad_albumes[llave_genero] = 1

    # Metodo para sacar el artista con mas canciones
    for llave in genero_cantidad_albumes:
        if(genero_cantidad_albumes[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            genero_con_mas_albumes[llave] = genero_cantidad_albumes[llave]
        elif(genero_cantidad_albumes[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            genero_con_mas_albumes = {}
            genero_con_mas_albumes[llave] = genero_cantidad_albumes[llave]
            mayor = genero_cantidad_albumes[llave]

    fichero = open("reporte_genero_mas_albumes.txt", 'w')
    fichero.write("\tReporte de genero mas albumes\n")
    for llave in genero_con_mas_albumes:
        fichero.write("___________________________________________________________________________________\n")
        linea = ["\tCodigo del genero: ", llave, "\n", "\n\t Cantidad de albums: ", str(genero_con_mas_albumes[llave]), "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarArtistaMasAlbumes(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    mayor = 0
    artistas_cantidad_albums = {}
    artistas_con_mas_albums = {}

    # Metodo para guardar la cantidad de canciones que tiene cada artista
    for llave_artista in DiccionarioArtistas:
        for llave_album in DiccionarioAlbums:
            if(DiccionarioAlbums[llave_album]["CodArtista"] == llave_artista):
                if(llave_artista in artistas_cantidad_albums):
                    artistas_cantidad_albums[llave_artista] += 1
                else:
                    artistas_cantidad_albums[llave_artista] = 1

    # Metodo para sacar el artista con mas canciones
    for llave in artistas_cantidad_albums:
        if(artistas_cantidad_albums[llave] == mayor): # Si los elementos tienen la misma cantidad de reproducciones que el mayor entra
            artistas_con_mas_albums[llave] = artistas_cantidad_albums[llave]
        elif(artistas_cantidad_albums[llave] > mayor): # Si el siguiente tiene más reproducciones que los elementos que estan en el diccionario entonces borrar el diccionario 
            artistas_con_mas_albums = {}
            artistas_con_mas_albums[llave] = artistas_cantidad_albums[llave]
            mayor = artistas_cantidad_albums[llave]

    fichero = open("reporte_artista_mas_albumes.txt", 'w')
    fichero.write("\tReporte de artista mas albumes\n")
    for llave in artistas_con_mas_albums:
        fichero.write("___________________________________________________________________________________\n")
        linea = ["\tCodigo del artista: ", llave, "\n", "\n\t Cantidad de albumes: ", str(artistas_con_mas_albums[llave]), "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarAlbumNuncaReproducido(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    albums_reproducidos = {}
    albums_nunca_reproducidos = {}

    for llave in HistorialCanciones:
        albums_reproducidos[DiccionarioCanciones[llave]["CodAlbum"]] = ""

    for llave in DiccionarioAlbums:
        if(not llave in albums_reproducidos):
            albums_nunca_reproducidos[llave] = ""

    fichero = open("reporte_album_nunca_reproducido.txt", 'w')
    fichero.write("\tReporte de album nunca reproducido\n")
    for llave in albums_nunca_reproducidos:
        fichero.write("___________________________________________________________________________________\n")
        linea = linea = ["\tCodigo de album: ", llave, "\n\tNombre del album: ", DiccionarioAlbums[llave]["Nombre:"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarArtistanuncaReproducido(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    artistas_reproducidos = {}
    artistas_nunca_reproducidos = {}

    for llave in HistorialCanciones:
        artistas_reproducidos[DiccionarioCanciones[llave]["CodArtista"]] = ""

    for llave in DiccionarioArtistas:
        if(not llave in artistas_reproducidos):
            artistas_nunca_reproducidos[llave] = ""

    fichero = open("reporte_artista_nunca_reproducido.txt", 'w')
    fichero.write("\tReporte de artista nunca reproducido\n")
    for llave in artistas_nunca_reproducidos:
        fichero.write("___________________________________________________________________________________\n")
        linea = linea = ["\tCodigo de artista: ", llave, "\n\tNombre del artista: ", DiccionarioArtistas[llave]["Nombre:"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

def ReportarPropietarioSinPlaylist(): # Listo (Hacer Pruebas)
    
    propietarios_con_playlist = {}

    for llave_propietario in DiccionarioPropietarios:
        for llave_playlist in DiccionarioPlaylist:
            if(llave_propietario == DiccionarioPlaylist[llave_playlist]["CodPropietario"]):
                propietarios_con_playlist[llave_propietario] = ""

    fichero = open("reporte_propietario_sin_playlist.txt", 'w')
    fichero.write("\tReporte de cancion nunca reproducida\n")
    for llave_propietario in DiccionarioPropietarios:
        if(not llave_propietario in propietarios_con_playlist):
            fichero.write("___________________________________________________________________________________\n")
            linea = linea = ["\tCodigo de propietario: ", llave_propietario, "\n\tNombre del propietario: ", DiccionarioPropietarios[llave_propietario]["Nombre:"], "\n"]
            linea_texto = " ".join(linea)
            fichero.write(linea_texto)
            fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')
    
def ReportarCancionNuncaReproducida(): # Listo (Hacer Pruebas) ANALIZAR SI ES NECESARIO PONER VALIDACIONES
    canciones_reproducidas = {}
    canciones_nunca_reproducidas = {}

    for llave in HistorialCanciones:
        canciones_reproducidas[DiccionarioCanciones[llave]["CodArtista"]] = ""

    for llave in DiccionarioCanciones:
        if(not llave in canciones_reproducidas):
            canciones_nunca_reproducidas[llave] = ""

    fichero = open("reporte_cancion_nunca_reproducida.txt", 'w')
    fichero.write("\tReporte de cancion nunca reproducida\n")
    for llave in canciones_nunca_reproducidas:
        fichero.write("___________________________________________________________________________________\n")
        linea = linea = ["\tCodigo de cancion: ", llave, "\n\tNombre del cancion: ", DiccionarioCanciones[llave]["Nombre:"], "\n"]
        linea_texto = " ".join(linea)
        fichero.write(linea_texto)
        fichero.write("___________________________________________________________________________________\n")
    fichero.close()
    messagebox.showinfo("Excelente", "Reporte generado de manera exitosa", icon='info')

######################################################################################################################################################################################################################################################################################################################

# ************** FUNCION DE ENVIAR FORMULARIO **************

def EnviarFormulario():
    fichero = open("formulario_Nombre_" + txtBox_nombre_formulario.get() + "_Correo_" + txtBox_correo.get() + "_Telefono_" + txtBox_telefono.get() +".txt", 'w')
    fichero.write("\t Formulario de contacto\n")
    fichero.write("___________________________________________________________________________________\n")
    fichero.write("Nombre: " + txtBox_nombre_formulario.get() + "\n")
    fichero.write("___________________________________________________________________________________\n")
    fichero.write("Correo: " + txtBox_correo.get() + "\n")
    fichero.write("___________________________________________________________________________________\n")
    fichero.write("Telefono: " + txtBox_telefono.get() + "\n")
    fichero.write("___________________________________________________________________________________\n")
    fichero.write("Mensaje: " + txtBox_mensaje.get() + "\n")
    fichero.close()
    labelResultadoSubVentanaContacto.config(text="El reporte se ha enviado de forma exitosa")


######################################################################################################################################################################################################################################################################################################################

# ************** FUNCIONES DE FACTURACIONES **************

def FacturacionAdministrador():
    codigo_propietario = txtBox_codigo_propietario.get()
    nombre = txtBox_nombre.get()
    costo = txtBox_costo.get()
    #descuento = txtBox_Descuento.get()
    total = int(costo)-((int(costo)*0)/100)

    if(codigo_propietario in DiccionarioPropietarios):
        if(DiccionarioPropietarios[codigo_propietario]["Estado"] == 1):
            fichero = open(codigo_propietario + ".txt", 'w')
            fichero.write("\t Factura\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Nombre: " + nombre + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Codigo Propietario: " + codigo_propietario + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Costo: $" + costo + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Descuento: 0 %\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Total: $" + str(total) + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Pagado: No\n")
            fichero.close()
            labelResultadoSubVentana.config(text="La factura se ha generado de manera exitosa")
        else:
            fichero = open(codigo_propietario + ".txt", 'w')
            fichero.write("\t Factura\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Nombre: " + nombre + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Codigo Propietario: " + codigo_propietario + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Costo: $" + costo + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Descuento: 0 %\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Total: $" + str(total) + "\n")
            fichero.write("___________________________________________________________________________________\n")
            fichero.write("Pagado: No\n")
            fichero.close()
            labelResultadoSubVentana.config(text="La factura se ha generado de manera exitosa")
    else:
        labelResultadoSubVentana.config(text="El codigo de propietario no existe")

def FacturacionPropietario():
    codigo_propietario = txtBox_codigo_propietario.get()
    with open(codigo_propietario + ".txt", 'r+') as fichero:
        # Leer todas las líneas del archivo
        lineas = fichero.readlines()
        # Iterar sobre cada línea para buscar la que contiene "Pagado:"
        for i, linea in enumerate(lineas):

            if "Pagado:" in linea:
                # Modificar la línea que contiene "Pagado:"
                lineas[i] = "Pagado: Si\n"
        
            # Volver al principio del archivo
        fichero.seek(0)
        # Escribir todas las líneas modificadas en el archivo
        fichero.writelines(lineas)

    labelResultadoSubVentana.config(text="La factura ha sido pagada de manera exitosa")
    
def Descuentos():
    codigo_propietario = txtBox_codigo_propietario.get()
    descuento = txtBox_Descuento.get()
    
    with open(codigo_propietario + ".txt", 'r+') as fichero:
        # Leer todas las líneas del archivo
        lineas = fichero.readlines()
        # Iterar sobre cada línea para buscar la que contiene "Pagado:"
        for i, linea in enumerate(lineas):
            if "Costo:" in linea:
                # Modificar la línea que contiene "Pagado:"
                costo = lineas[i].split(": $")[1]

            if "Descuento:" in linea:
                # Modificar la línea que contiene "Pagado:"
                lineas[i] = "Descuento: " + descuento + "\n"
            
            if "Total:" in linea:
                # Modificar la línea que contiene "Pagado:"
                lineas[i] = "Total: " + str(int(costo)-((int(costo)*int(descuento))/100)) + "\n"

        # Volver al principio del archivo
        fichero.seek(0)
        # Escribir todas las líneas modificadas en el archivo
        fichero.writelines(lineas)
        labelResultadoSubVentana.config(text="El descuento se ha aplicado correctamente")

  

########################################################################################################################################################################################################################################################################

################################################### FRONTEND ###################################################

################################################### FUNCION PRINCIPAL PARA SUBVENTANA ################################################### 

def SubVentana(codigo_administrador = True, codigo_propietario = True, codigo_playlist = True, codigo_genero = True, codigo_artista = True, codigo_album = True, codigo_cancion = True, nombre = True, nummembresia = True, Estado = True, nombre_ventana = "", texto_boton = "", texto_titulo = "", accion_boton = "", nombreLabel = ""):
    global txtBox_codigo_administrador
    global txtBox_codigo_propietario
    global txtBox_codigo_playlist
    global txtBox_codigo_genero
    global txtBox_codigo_artista
    global txtBox_codigo_album
    global txtBox_codigo_cancion
    global txtBox_nombre
    global txtBox_nummembresia
    global txtBox_estado
    global labelResultadoSubVentana

    Sub_Ventana = tk.Toplevel()
    

    # Configuracion general
    Sub_Ventana.geometry("650x650")
    Sub_Ventana.title(nombre_ventana)
    Sub_Ventana.configure(bg="black")
    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")
    Fuente_Botones = font.Font(weight="bold", family="Arial", size="11")
    Color_Fuentes = "White"
    color_bg = "black" 
    Estilos = {"bg":"black"}

    # Establecer objetos de la SubVentana
    # Botones
    btn_funciones = tk.Button(Sub_Ventana, text=texto_boton, font=Fuente_Botones, fg=Color_Fuentes, bg=color_bg, border=0, command=accion_boton)
    # Labels
    labelTitulo = tk.Label(Sub_Ventana, text=texto_titulo, font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelAdministrador = tk.Label(Sub_Ventana, text="Ingrese el codigo de administrador: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelPropietario = tk.Label(Sub_Ventana, text="Ingrese el codigo de propietario: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelPlaylist = tk.Label(Sub_Ventana, text="Ingrese el codigo de playlist: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelGenero = tk.Label(Sub_Ventana, text="Ingrese el codigo de genero: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelArtista = tk.Label(Sub_Ventana, text="Ingrese el codigo de artista: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelAlbum = tk.Label(Sub_Ventana, text="Ingrese el codigo de album: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelCancion = tk.Label(Sub_Ventana, text="Ingrese el codigo de cancion: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelNombre = tk.Label(Sub_Ventana, text=nombreLabel, font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelNummembresia = tk.Label(Sub_Ventana, text="Ingrese el numero de membresia del propietario", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelEstado = tk.Label(Sub_Ventana, text="Ingrese el estado del propietario", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)

    labelResultadoSubVentana = tk.Label(Sub_Ventana, text="", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)

    # TextBox
    txtBox_codigo_administrador = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_codigo_propietario = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_codigo_playlist = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_codigo_genero = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_codigo_artista = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_codigo_album = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_codigo_cancion = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_nombre = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_nummembresia = tk.Entry(Sub_Ventana,font=Fuente_Textos)
    txtBox_estado = tk.Entry(Sub_Ventana,font=Fuente_Textos)

    # Estilos de los objetos
    labelTitulo.configure(Estilos)
    labelAdministrador.configure(Estilos)
    labelPropietario.configure(Estilos)
    labelPlaylist.configure(Estilos)
    labelGenero.configure(Estilos)
    labelArtista.configure(Estilos)
    labelAlbum.configure(Estilos)
    labelCancion.configure(Estilos)
    labelNombre.configure(Estilos)
    labelNummembresia.configure(Estilos)
    labelEstado.configure(Estilos)
    labelResultadoSubVentana.configure(Estilos)

    # Para configurar las columnas
    Sub_Ventana.grid_columnconfigure(0, weight=1)
    Sub_Ventana.grid_columnconfigure(1, weight=1)
    Sub_Ventana.grid_columnconfigure(2, weight=1)

    # Para configurar las filas
    Sub_Ventana.grid_columnconfigure(0, weight=1)
    Sub_Ventana.grid_columnconfigure(1, weight=1)
    Sub_Ventana.grid_columnconfigure(2, weight=1)


    # Dibujar en la pantalla
    labelTitulo.grid(row=1, column=1, padx=10, pady=10)
    
    labelAdministrador.grid(row=2, column=1, padx=10, pady=10)
    txtBox_codigo_administrador.grid(row=3, column=1, padx=10, pady=5)

    labelPropietario.grid(row=4, column=1, padx=10, pady=10)
    txtBox_codigo_propietario.grid(row=5, column=1, padx=10, pady=5)
    
    labelPlaylist.grid(row=6, column=1, padx=10, pady=10)
    txtBox_codigo_playlist.grid(row=7, column=1, padx=10, pady=5)

    labelGenero.grid(row=8, column=1, padx=10, pady=10)
    txtBox_codigo_genero.grid(row=9, column=1, padx=10, pady=5)
    
    labelArtista.grid(row=10, column=1, padx=10, pady=10)
    txtBox_codigo_artista.grid(row=11, column=1, padx=10, pady=5)
    
    labelAlbum.grid(row=12, column=1, padx=10, pady=10)
    txtBox_codigo_album.grid(row=13, column=1, padx=10, pady=5)
    
    labelCancion.grid(row=14, column=1, padx=10, pady=10)
    txtBox_codigo_cancion.grid(row=15, column=1, padx=10, pady=5)

    labelCancion.grid(row=16, column=1, padx=10, pady=10)
    txtBox_codigo_cancion.grid(row=17, column=1, padx=10, pady=5)
    
    labelNombre.grid(row=18, column=1, padx=10, pady=10)
    txtBox_nombre.grid(row=19, column=1, padx=10, pady=5)

    labelNummembresia.grid(row=20, column=1, padx=10, pady=10)
    txtBox_nummembresia.grid(row=21, column=1, padx=10, pady=5)

    labelEstado.grid(row=22, column=1, padx=10, pady=10)
    txtBox_estado.grid(row=23, column=1, padx=10, pady=5)
    
    btn_funciones.grid(row=24, column=1, padx=10, pady=10)
    labelResultadoSubVentana.grid(row=25, column=1, padx=10, pady=5)

    if(codigo_administrador == False):
        labelAdministrador.grid_forget()
        txtBox_codigo_administrador.grid_forget()
    if(codigo_propietario == False):
        labelPropietario.grid_forget()
        txtBox_codigo_propietario.grid_forget()
    if(codigo_playlist == False):
        labelPlaylist.grid_forget()
        txtBox_codigo_playlist.grid_forget()
    if(codigo_genero == False):
        labelGenero.grid_forget()
        txtBox_codigo_genero.grid_forget()
    if(codigo_artista == False):
        labelArtista.grid_forget()
        txtBox_codigo_artista.grid_forget()
    if(codigo_album == False):
        labelAlbum.grid_forget()
        txtBox_codigo_album.grid_forget()
    if(codigo_cancion == False):
        labelCancion.grid_forget()
        txtBox_codigo_cancion.grid_forget()
    if(nombre == False):
        labelNombre.grid_forget()
        txtBox_nombre.grid_forget()
    if(nummembresia == False):
        labelNummembresia.grid_forget()
        txtBox_nummembresia.grid_forget()
    if(Estado == False):
        labelEstado.grid_forget()
        txtBox_estado.grid_forget()

################################################### FUNCION PRINCIPAL PARA SUBVENTANA DE CONTACTO ################################################### 

def SubVentanaContacto():
    global txtBox_nombre_formulario
    global txtBox_correo
    global txtBox_telefono
    global txtBox_mensaje
    global labelResultadoSubVentanaContacto

    Sub_Ventana_Contacto = tk.Toplevel()
    

    # Configuracion general
    Sub_Ventana_Contacto.geometry("650x650")
    Sub_Ventana_Contacto.title("Formulario de contacto")
    Sub_Ventana_Contacto.configure(bg="black")
    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")
    Fuente_Botones = font.Font(weight="bold", family="Arial", size="11")
    Color_Fuentes = "White"
    color_bg = "black" 
    Estilos = {"bg":"black"}

    # Establecer objetos de la SubVentana
    # Botones
    btn_enviar_formulario = tk.Button(Sub_Ventana_Contacto, text="Enviar formulario", font=Fuente_Botones, fg=Color_Fuentes, bg=color_bg, border=0, command=EnviarFormulario)
    # Labels
    labelTitulo = tk.Label(Sub_Ventana_Contacto, text="Contactenos", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelNombre = tk.Label(Sub_Ventana_Contacto, text="Ingrese su nombre:", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelCorreo = tk.Label(Sub_Ventana_Contacto, text="Ingrese su correo electronico:", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelNumTel = tk.Label(Sub_Ventana_Contacto, text="Ingrese su numero de telefono", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelMensaje = tk.Label(Sub_Ventana_Contacto, text="Ingrese el mensaje:", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)


    labelResultadoSubVentanaContacto = tk.Label(Sub_Ventana_Contacto, text="", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)

    # TextBox
    txtBox_nombre_formulario = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)
    txtBox_correo = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)
    txtBox_telefono = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)
    txtBox_mensaje = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)


    # Estilos de los objetos
    labelTitulo.configure(Estilos)
    labelNombre.configure(Estilos)
    labelCorreo.configure(Estilos)
    labelNumTel.configure(Estilos)
    labelMensaje.configure(Estilos)

    # Para configurar las columnas
    Sub_Ventana_Contacto.grid_columnconfigure(0, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(1, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(2, weight=1)

    # Para configurar las filas
    Sub_Ventana_Contacto.grid_columnconfigure(0, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(1, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(2, weight=1)


    # Dibujar en la pantalla
    labelTitulo.grid(row=1, column=1, padx=10, pady=10)
    
    labelNombre.grid(row=2, column=1, padx=10, pady=10)
    txtBox_nombre_formulario.grid(row=3, column=1, padx=10, pady=5)

    labelCorreo.grid(row=4, column=1, padx=10, pady=10)
    txtBox_correo.grid(row=5, column=1, padx=10, pady=5)
    
    labelNumTel.grid(row=6, column=1, padx=10, pady=10)
    txtBox_telefono.grid(row=7, column=1, padx=10, pady=5)

    labelMensaje.grid(row=8, column=1, padx=10, pady=10)
    txtBox_mensaje.grid(row=9, column=1, padx=10, pady=5)

    btn_enviar_formulario.grid(row=10, column=1, padx=10, pady=10)
    labelResultadoSubVentanaContacto.grid(row=11, column=1, padx=10, pady=5)

################################################### FUNCION PRINCIPAL PARA SUBVENTANA DE ACERCA DE ################################################### 

def SubVentanaAcercaDe():

    Sub_Ventana_Acerca_De = tk.Toplevel()
    
    Informacion ="Este reproductor de musica fue diseñado y programado por Andrés Baldi Mora\n como parte de un proyecto para la empresa conocida con el nombre\n Instituto Tecnológico De Costa Rica en el año 2024"

    # Configuracion general
    Sub_Ventana_Acerca_De.geometry("650x650")
    Sub_Ventana_Acerca_De.title("Acerca de")
    Sub_Ventana_Acerca_De.configure(bg="black")
    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")
    Color_Fuentes = "White"
    color_bg = "black" 
    Estilos = {"bg":"black"}

    # Establecer objetos de la SubVentana
    # Botones
    # Labels
    labelTitulo = tk.Label(Sub_Ventana_Acerca_De, text="Acerca de", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelInformacion = tk.Label(Sub_Ventana_Acerca_De, text=Informacion, font=Fuente_Textos, fg=Color_Fuentes, bg=color_bg, border=0)

    #Imagen = PhotoImage(file="propietarios.png")
    #Imagen = Imagen.subsample(2)
    #Imagen1 = tk.Label(Sub_Ventana_Acerca_De, image=Imagen)

    #Imagen1.grid(row=3, column=1, padx=10, pady=10)

    # Estilos de los objetos
    labelTitulo.configure(Estilos)
    labelInformacion.configure(Estilos)


    # Para configurar las columnas
    Sub_Ventana_Acerca_De.grid_columnconfigure(0, weight=1)
    Sub_Ventana_Acerca_De.grid_columnconfigure(1, weight=1)
    Sub_Ventana_Acerca_De.grid_columnconfigure(2, weight=1)

    # Para configurar las filas
    Sub_Ventana_Acerca_De.grid_columnconfigure(0, weight=1)
    Sub_Ventana_Acerca_De.grid_columnconfigure(1, weight=1)
    Sub_Ventana_Acerca_De.grid_columnconfigure(2, weight=1)


    # Dibujar en la pantalla
    labelTitulo.grid(row=1, column=1, padx=10, pady=10)
    
    labelInformacion.grid(row=2, column=1, padx=10, pady=10)

################################################### FUNCION PRINCIPAL PARA SUBVENTANA DE FACTURACION Y DESCUENTOS ################################################### 

def SubVentanaFacturacion(nombre_ventana, texto_boton, tipo_ventana, accion_boton):
    global txtBox_codigo_propietario
    global txtBox_nombre
    global txtBox_costo
    global txtBox_Descuento
    global labelResultadoSubVentana

    Sub_Ventana_Contacto = tk.Toplevel()
    

    # Configuracion general
    Sub_Ventana_Contacto.geometry("650x650")
    Sub_Ventana_Contacto.title(nombre_ventana)
    Sub_Ventana_Contacto.configure(bg="black")
    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")
    Fuente_Botones = font.Font(weight="bold", family="Arial", size="11")
    Color_Fuentes = "White"
    color_bg = "black" 
    Estilos = {"bg":"black"}

    # Establecer objetos de la SubVentana
    # Botones
    btn_enviar_formulario = tk.Button(Sub_Ventana_Contacto, text=texto_boton, font=Fuente_Botones, fg=Color_Fuentes, bg=color_bg, border=0, command=accion_boton)
    # Labels
    labelTitulo = tk.Label(Sub_Ventana_Contacto, text=texto_boton, font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelCodPropietario = tk.Label(Sub_Ventana_Contacto, text="Ingrese el codigo del propietario:", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelNombre = tk.Label(Sub_Ventana_Contacto, text="Ingrese el nombre del propietario:", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelCostoMem = tk.Label(Sub_Ventana_Contacto, text="Ingrese el costo de la membresia: ", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)
    labelDescuento = tk.Label(Sub_Ventana_Contacto, text="Ingrese el descuento", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)


    labelResultadoSubVentana = tk.Label(Sub_Ventana_Contacto, text="", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg, border=0)

    # TextBox
    txtBox_codigo_propietario = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)
    txtBox_nombre = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)
    txtBox_costo = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)
    txtBox_Descuento = tk.Entry(Sub_Ventana_Contacto,font=Fuente_Textos)


    # Estilos de los objetos
    labelTitulo.configure(Estilos)
    labelCodPropietario.configure(Estilos)
    labelNombre.configure(Estilos)
    labelCostoMem.configure(Estilos)
    labelDescuento.configure(Estilos)

    # Para configurar las columnas
    Sub_Ventana_Contacto.grid_columnconfigure(0, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(1, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(2, weight=1)

    # Para configurar las filas
    Sub_Ventana_Contacto.grid_columnconfigure(0, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(1, weight=1)
    Sub_Ventana_Contacto.grid_columnconfigure(2, weight=1)


    # Dibujar en la pantalla
    labelTitulo.grid(row=1, column=1, padx=10, pady=10)
    
    labelCodPropietario.grid(row=2, column=1, padx=10, pady=10)
    txtBox_codigo_propietario.grid(row=3, column=1, padx=10, pady=5)

    labelNombre.grid(row=4, column=1, padx=10, pady=10)
    txtBox_nombre.grid(row=5, column=1, padx=10, pady=5)
    
    labelCostoMem.grid(row=6, column=1, padx=10, pady=10)
    txtBox_costo.grid(row=7, column=1, padx=10, pady=5)

    labelDescuento.grid(row=8, column=1, padx=10, pady=10)
    txtBox_Descuento.grid(row=9, column=1, padx=10, pady=5)

    btn_enviar_formulario.grid(row=10, column=1, padx=10, pady=10)
    labelResultadoSubVentana.grid(row=11, column=1, padx=10, pady=5)

    if(tipo_ventana == 0): # Administrador
        labelDescuento.grid_forget()
        txtBox_Descuento.grid_forget()
    elif(tipo_ventana == 1): # Propietario
        labelCostoMem.grid_forget()
        txtBox_costo.grid_forget()
        labelNombre.grid_forget()
        txtBox_nombre.grid_forget()
        labelDescuento.grid_forget()
        txtBox_Descuento.grid_forget()    
    elif(tipo_ventana == 2): # Descuentos (Administrador)
        labelCostoMem.grid_forget()
        txtBox_costo.grid_forget()
        labelNombre.grid_forget()
        txtBox_nombre.grid_forget()

####################################  FUNCIONES PARA ABRIR SUBVENTANAS DE FACTURACION #################################### 

def AbrirSubVentanaFacturacionAdministrador():
    SubVentanaFacturacion(nombre_ventana="Facturacion Administrador", texto_boton="Generar Factura", tipo_ventana=0, accion_boton=FacturacionAdministrador)

def AbrirSubVentanaFacturacionPropietario():
    SubVentanaFacturacion(nombre_ventana="Facturacion Propietario", texto_boton="Pagar Factura", tipo_ventana=1, accion_boton=FacturacionPropietario)

def AbrirSubVentanaDescuentos():
    SubVentanaFacturacion(nombre_ventana="Descuentos", texto_boton="Aplicar Descuento", tipo_ventana=2, accion_boton=Descuentos)

####################################  FUNCIONES PARA ABRIR SUBVENTANAS DE REPORTES #################################### 

def AbrirSubVentanaReportarPlaylist():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Reportar Playlists", texto_boton="Reportar Playlist", texto_titulo="Reportar Playlists", accion_boton=ReportarPlayList)

def AbrirSubVentanaReportarArtistas():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_propietario=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Reportar Artistas", texto_boton="Reportar Artista", texto_titulo="Reportar Artistas", accion_boton=ReportarArtista)

def AbrirSubVentanaReportarAlbum():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_propietario=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Reportar Albumes", texto_boton="Reportar Album", texto_titulo="Reportar Albumes", accion_boton=ReportarAlbum)

def AbrirSubVentanaReportarCanciones():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_propietario=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Reportar Canciones", texto_boton="Reportar Cancion", texto_titulo="Reportar Canciones", accion_boton=ReportarCancion)

####################################  FUNCIONES PARA ABRIR SUBVENTANAS DE BUSCAR #################################### 

def AbrirSubVentanaBuscarCancion():
    SubVentana(codigo_administrador= False, codigo_propietario= False,nombre=False, nummembresia = False, Estado = False, nombre_ventana="Buscar Canciones", texto_boton="Buscar Cancion", texto_titulo="Buscar Canciones", accion_boton=BuscarCancion)

def AbrirSubVentanaBuscarAlbum():
    SubVentana(codigo_administrador= False, codigo_cancion=False, codigo_genero=False, codigo_playlist=False, codigo_propietario=False, nombre=False, nummembresia = False, Estado = False,nombre_ventana="Buscar Albumes", texto_boton="Buscar Album", texto_titulo="Buscar Albumes", accion_boton=BuscarAlbum)

def AbrirSubVentanaBuscarArtista():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Buscar Artistas", texto_boton="Buscar Artista", texto_titulo="Buscar Artistas", accion_boton=BuscarArtista)

def AbrirSubVentanaBuscarGenero():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Buscar Generos", texto_boton="Buscar Genero", texto_titulo="Buscar Generos", accion_boton=BuscarGenero)

def AbrirSubVentanaBuscarPlaylist():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_genero=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Buscar Playlists", texto_boton="Buscar Playlist", texto_titulo="Buscar Playlists", accion_boton=BuscarPlayList)

def AbrirSubVentanaBuscarPropietario():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Buscar Propietarios", texto_boton="Buscar Propietario", texto_titulo="Buscar Propietarios", accion_boton=BuscarPropietario)

def AbrirSubVentanaBuscarAdministrador():
    SubVentana(codigo_propietario= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Buscar Administradores", texto_boton="Buscar Administrador", texto_titulo="Buscar Administradores", accion_boton=BuscarAdministrador)

####################################  FUNCIONES PARA ABRIR SUBVENTANAS DE INSERTAR #################################### 

def AbrirSubVentanaInsertarCancion():
    SubVentana(codigo_administrador= False, codigo_propietario= False, nummembresia = False, Estado = False, nombre_ventana="Insertar Canciones", texto_boton="Insertar Canción", texto_titulo="Insertar Canciones", nombreLabel="Nombre de la canción", accion_boton=InsertarCancion)

def AbrirSubVentanaInsertarAlbum():
    SubVentana(codigo_administrador= False, codigo_cancion=False, codigo_genero=False, codigo_playlist=False, codigo_propietario=False, nummembresia = False, Estado = False, nombre_ventana="Insertar Albumes", texto_boton="Insertar Album", texto_titulo="Insertar Albumes", nombreLabel="Nombre del album",accion_boton=InsertarAlbum)

def AbrirSubVentanaInsertarArtista():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nummembresia = False, Estado = False, nombre_ventana="Insertar Artistas", texto_boton="Insertar Artista", texto_titulo="Insertar Artistas", nombreLabel="Nombre del artista", accion_boton=InsertarArtista)

def AbrirSubVentanaInsertarGenero():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nummembresia = False, Estado = False, nombre_ventana="Insertar Generos", texto_boton="Insertar Genero", texto_titulo="Insertar Generos", nombreLabel="Nombre del genero", accion_boton=InsertarGenero)

def AbrirSubVentanaInsertarPlaylist():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_genero=False, nummembresia = False, Estado = False, nombre_ventana="Insertar Playlists", texto_boton="Insertar Playlist", texto_titulo="Insertar Playlists", nombreLabel="Nombre de la playlist", accion_boton=InsertarPlayList)

def AbrirSubVentanaInsertarPropietario():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nombre_ventana="Insertar Propietarios", texto_boton="Insertar Propietario", texto_titulo="Insertar Propietarios", nombreLabel="Nombre del propietario", accion_boton=InsertarPropietario)

def AbrirSubVentanaInsertarAdministrador():
    SubVentana(codigo_propietario= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nummembresia = False, Estado = False, nombre_ventana="Insertar Administradores", texto_boton="Insertar Administrador", texto_titulo="Insertar Administradores", nombreLabel="Nombre del administrador", accion_boton=InsertarAdministrador)

####################################  FUNCIONES PARA ABRIR SUBVENTANAS DE MODIFICAR #################################### 

def AbrirSubVentanaModificarCancion():
    SubVentana(codigo_administrador= False, codigo_propietario= False, nummembresia = False, Estado = False, nombre_ventana="Modificar Canciones", texto_boton="Modificar Canción", texto_titulo="Modificar Canciones", nombreLabel="Nombre de la canción", accion_boton=ModificarCancion)

def AbrirSubVentanaModificarAlbum():
    SubVentana(codigo_administrador= False, codigo_cancion=False, codigo_genero=False, codigo_playlist=False, codigo_propietario=False, nummembresia = False, Estado = False, nombre_ventana="Modificar Albumes", texto_boton="Modificar Album", texto_titulo="Modificar Albumes", nombreLabel="Nombre del album",accion_boton=ModificarAlbum)

def AbrirSubVentanaModificarArtista():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nummembresia = False, Estado = False, nombre_ventana="Modificar Artistas", texto_boton="Modificar Artista", texto_titulo="Modificar Artistas", nombreLabel="Nombre del artista", accion_boton=ModificarArtista)

def AbrirSubVentanaModificarGenero():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nummembresia = False, Estado = False, nombre_ventana="Modificar Generos", texto_boton="Modificar Genero", texto_titulo="Modificar Generos", nombreLabel="Nombre del genero", accion_boton=ModificarGenero)

def AbrirSubVentanaModificarPlaylist():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_genero=False, nummembresia = False, Estado = False, nombre_ventana="Modificar Playlists", texto_boton="Modificar Playlist", texto_titulo="Modificar Playlists", nombreLabel="Nombre de la playlist", accion_boton=ModificarPlayList)

def AbrirSubVentanaModificarPropietario():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nummembresia = False, Estado = False, nombre_ventana="Modificar Propietarios", texto_boton="Modificar Propietario", texto_titulo="Modificar Propietarios", nombreLabel="Nombre del propietario", accion_boton=ModificarPropietario)

def AbrirSubVentanaModificarAdministrador():
    SubVentana(codigo_propietario= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nummembresia = False, Estado = False, nombre_ventana="Modificar Administradores", texto_boton="Modificar Administrador", texto_titulo="Modificar Administradores", nombreLabel="Nombre del administrador", accion_boton=ModificarAdministrador)

####################################  FUNCIONES PARA ABRIR SUBVENTANAS DE ELIMINAR #################################### 

def AbrirSubVentanaEliminarCancion():
    SubVentana(codigo_administrador= False, codigo_propietario= False,nombre=False, nummembresia = False, Estado = False, nombre_ventana="Eliminar Canciones", texto_boton="Eliminar Cancion", texto_titulo="Eliminar Canciones", accion_boton=EliminarCancion)

def AbrirSubVentanaEliminarAlbum():
    SubVentana(codigo_administrador= False, codigo_cancion=False, codigo_genero=False, codigo_playlist=False, codigo_propietario=False, nombre=False, nummembresia = False, Estado = False,nombre_ventana="Eliminar Albumes", texto_boton="Eliminar Album", texto_titulo="Eliminar Albumes", accion_boton=EliminarAlbum)

def AbrirSubVentanaEliminarArtista():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Eliminar Artistas", texto_boton="Eliminar Artista", texto_titulo="Eliminar Artistas", accion_boton=EliminarArtista)

def AbrirSubVentanaEliminarGenero():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_playlist=False, codigo_propietario=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Eliminar Generos", texto_boton="Eliminar Genero", texto_titulo="Eliminar Generos", accion_boton=EliminarGenero)

def AbrirSubVentanaEliminarPlaylist():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_cancion=False, codigo_genero=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Eliminar Playlists", texto_boton="Eliminar Playlist", texto_titulo="Eliminar Playlists", accion_boton=EliminarPlayList)

def AbrirSubVentanaEliminarPropietario():
    SubVentana(codigo_administrador= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Eliminar Propietarios", texto_boton="Eliminar Propietario", texto_titulo="Eliminar Propietarios", accion_boton=EliminarPropietario)

def AbrirSubVentanaEliminarAdministrador():
    SubVentana(codigo_propietario= False, codigo_album=False, codigo_artista=False, codigo_genero=False, codigo_cancion=False, codigo_playlist=False, nombre=False, nummembresia = False, Estado = False, nombre_ventana="Eliminar Administradores", texto_boton="Eliminar Administrador", texto_titulo="Eliminar Administradores", accion_boton=EliminarAdministrador)


######################################################################################################################################################################################################################################################################################################################
# Ventana Menu
# Funciones de la ventana menu

def MostrarOcultarBotonesPagos():

    boton_artistas.grid_remove()
    boton_propietarios.grid_remove()
    boton_administradores.grid_remove()
    boton_genero.grid_remove()
    boton_canciones.grid_remove()
    boton_album.grid_remove()
    boton_playlist.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()

    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()

    if boton_facturacion.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_facturacion.grid_remove()
        boton_descuento.grid_remove()
    else:
        boton_facturacion.grid()
        boton_descuento.grid()

def MostrarOcultarBotonesUsuarios():

    boton_genero.grid_remove()
    boton_canciones.grid_remove()
    boton_album.grid_remove()
    boton_playlist.grid_remove()
    boton_artistas.grid_remove()
    boton_descuento.grid_remove()
    boton_facturacion.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()

    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()

    if boton_administradores.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_propietarios.grid_remove()
        boton_administradores.grid_remove()
    else:
        boton_administradores.grid()
        boton_propietarios.grid()

def MostrarOcultarBotonesAlbumes():

    boton_playlist.grid_remove()
    boton_artistas.grid_remove()
    boton_propietarios.grid_remove()
    boton_facturacion.grid_remove()
    boton_descuento.grid_remove()
    boton_administradores.grid_remove()
    boton_genero.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()

    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()

    if boton_album.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_canciones.grid_remove()
        boton_album.grid_remove()
    else:
        boton_album.grid()
        boton_canciones.grid()

def MostrarOcultarBotonesMusica():
        
    boton_propietarios.grid_remove()
    boton_facturacion.grid_remove()
    boton_descuento.grid_remove()
    boton_administradores.grid_remove()
    boton_canciones.grid_remove()
    boton_album.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()

    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()

    if boton_genero.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_genero.grid_remove()
        boton_artistas.grid_remove()
        boton_playlist.grid_remove()
    else:
        boton_genero.grid()
        boton_artistas.grid()
        boton_playlist.grid()

def MostrarOcultarBotonesSecundariosGenero():

    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()
    
    if boton_musica_insertar.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_musica_insertar.grid_remove()
        boton_musica_modificar.grid_remove()
        boton_musica_buscar.grid_remove()
        boton_musica_eliminar.grid_remove()
    else:
        boton_musica_insertar.grid()
        boton_musica_modificar.grid()
        boton_musica_buscar.grid()
        boton_musica_eliminar.grid()

        boton_musica_insertar.configure(text="Insertar Genero", command=AbrirSubVentanaInsertarGenero)
        boton_musica_modificar.configure(text="Modificar Genero", command=AbrirSubVentanaModificarGenero)
        boton_musica_buscar.configure(text="Buscar Genero", command=AbrirSubVentanaBuscarGenero)
        boton_musica_eliminar.configure(text="Eliminar Genero", command=AbrirSubVentanaEliminarGenero)

def MostrarOcultarBotonesSecundariosArtistas():

    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()
    
    if boton_musica_insertar.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_musica_insertar.grid_remove()
        boton_musica_modificar.grid_remove()
        boton_musica_buscar.grid_remove()
        boton_musica_eliminar.grid_remove()
    else:
        boton_musica_insertar.grid()
        boton_musica_modificar.grid()
        boton_musica_buscar.grid()
        boton_musica_eliminar.grid()

        boton_musica_insertar.configure(text="Insertar Artista", command=AbrirSubVentanaInsertarArtista)
        boton_musica_modificar.configure(text="Modificar Artista", command=AbrirSubVentanaModificarArtista)
        boton_musica_buscar.configure(text="Buscar Artista", command=AbrirSubVentanaBuscarArtista)
        boton_musica_eliminar.configure(text="Eliminar Artista", command=AbrirSubVentanaEliminarArtista)

def MostrarOcultarBotonesSecundariosPlaylist():
    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()
    
    if boton_musica_insertar.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_musica_insertar.grid_remove()
        boton_musica_modificar.grid_remove()
        boton_musica_buscar.grid_remove()
        boton_musica_eliminar.grid_remove()
    else:
        boton_musica_insertar.grid()
        boton_musica_modificar.grid()
        boton_musica_buscar.grid()
        boton_musica_eliminar.grid()

        boton_musica_insertar.configure(text="Insertar Playlist", command=AbrirSubVentanaInsertarPlaylist)
        boton_musica_modificar.configure(text="Modificar Playlist", command=AbrirSubVentanaModificarPlaylist)
        boton_musica_buscar.configure(text="Buscar Playlist", command=AbrirSubVentanaBuscarPlaylist)
        boton_musica_eliminar.configure(text="Eliminar Playlist", command=AbrirSubVentanaEliminarPlaylist)

def MostrarOcultarBotonesSecundariosAlbum():

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()
    
    if boton_musica_insertar.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_albumes_insertar.grid_remove()
        boton_albumes_modificar.grid_remove()
        boton_albumes_buscar.grid_remove()
        boton_albumes_eliminar.grid_remove()
    else:
        boton_albumes_insertar.grid()
        boton_albumes_modificar.grid()
        boton_albumes_buscar.grid()
        boton_albumes_eliminar.grid()

        boton_albumes_insertar.configure(text="Insertar Album", command=AbrirSubVentanaInsertarAlbum)
        boton_albumes_modificar.configure(text="Modificar Album", command=AbrirSubVentanaModificarAlbum)
        boton_albumes_buscar.configure(text="Buscar Album", command=AbrirSubVentanaBuscarAlbum)
        boton_albumes_eliminar.configure(text="Eliminar Album", command=AbrirSubVentanaEliminarAlbum)

def MostrarOcultarBotonesSecundariosCanciones():
    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()
    
    if boton_albumes_insertar.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_albumes_insertar.grid_remove()
        boton_albumes_modificar.grid_remove()
        boton_albumes_buscar.grid_remove()
        boton_albumes_eliminar.grid_remove()
    else:
        boton_albumes_insertar.grid()
        boton_albumes_modificar.grid()
        boton_albumes_buscar.grid()
        boton_albumes_eliminar.grid()

        boton_albumes_insertar.configure(text="Insertar Canciones", command=AbrirSubVentanaInsertarCancion)
        boton_albumes_modificar.configure(text="Modificar Canciones", command=AbrirSubVentanaModificarCancion)
        boton_albumes_buscar.configure(text="Buscar Canciones", command=AbrirSubVentanaBuscarCancion)
        boton_albumes_eliminar.configure(text="Eliminar Canciones", command=AbrirSubVentanaEliminarCancion)

def MostrarOcultarBotonesSecundariosAdministradores():
    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()
    
    if boton_usuarios_insertar.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_usuarios_insertar.grid_remove()
        boton_usuarios_modificar.grid_remove()
        boton_usuarios_buscar.grid_remove()
        boton_usuarios_eliminar.grid_remove()
    else:
        boton_usuarios_insertar.grid()
        boton_usuarios_modificar.grid()
        boton_usuarios_buscar.grid()
        boton_usuarios_eliminar.grid()

        boton_usuarios_insertar.configure(text="Insertar Administrador", command=AbrirSubVentanaInsertarAdministrador)
        boton_usuarios_modificar.configure(text="Modificar Administrador", command=AbrirSubVentanaModificarAdministrador)
        boton_usuarios_buscar.configure(text="Buscar Administrador", command=AbrirSubVentanaBuscarAdministrador)
        boton_usuarios_eliminar.configure(text="Eliminar Administrador", command=AbrirSubVentanaEliminarAdministrador)

def MostrarOcultarBotonesSecundariosPropietarios():
    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()
    
    if boton_usuarios_insertar.winfo_viewable():  # Verificar si los botones secundarios están visibles
        boton_usuarios_insertar.grid_remove()
        boton_usuarios_modificar.grid_remove()
        boton_usuarios_buscar.grid_remove()
        boton_usuarios_eliminar.grid_remove()
    else:
        boton_usuarios_insertar.grid()
        boton_usuarios_modificar.grid()
        boton_usuarios_buscar.grid()
        boton_usuarios_eliminar.grid()

        boton_usuarios_insertar.configure(text="Insertar Propietario", command=AbrirSubVentanaInsertarPropietario)
        boton_usuarios_modificar.configure(text="Modificar Propietario", command=AbrirSubVentanaModificarPropietario)
        boton_usuarios_buscar.configure(text="Buscar Propietario", command=AbrirSubVentanaBuscarPropietario)
        boton_usuarios_eliminar.configure(text="Eliminar Propietario", command=AbrirSubVentanaEliminarPropietario)

def MenuPrincipal(administrador = False):
    global VentanaMenu 
    global txtBox_codigo
    global labelError
    global boton_genero, boton_artistas, boton_administradores, boton_album, boton_descuento, boton_facturacion, boton_canciones, boton_propietarios, boton_playlist
    global boton_musica_insertar, boton_musica_modificar, boton_musica_buscar, boton_musica_eliminar, boton_usuarios_insertar, boton_usuarios_modificar, boton_usuarios_buscar, boton_usuarios_eliminar, boton_albumes_insertar, boton_albumes_modificar, boton_albumes_buscar, boton_albumes_eliminar
    VentanaMenu = tk.Tk()

    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Menus = font.Font(family="Arial", size="10")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")
    Fuente_Botones = font.Font(weight="bold", family="Arial", size="11")
    Color_Fuentes = "White"
    color_bg = "black"    
    VentanaMenu.configure(bg=color_bg)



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
    submenu_mantenimiento_insercion.add_command(label="Insertar Administrador", font=Fuente_Menus, command=AbrirSubVentanaInsertarAdministrador)
    submenu_mantenimiento_insercion.add_command(label="Insertar Propietario", font=Fuente_Menus, command=AbrirSubVentanaInsertarPropietario)
    submenu_mantenimiento_insercion.add_command(label="Insertar Playlist", font=Fuente_Menus, command=AbrirSubVentanaInsertarPlaylist)
    submenu_mantenimiento_insercion.add_command(label="Insertar Género", font=Fuente_Menus, command=AbrirSubVentanaInsertarGenero)
    submenu_mantenimiento_insercion.add_command(label="Insertar Album", font=Fuente_Menus, command=AbrirSubVentanaInsertarAlbum)
    submenu_mantenimiento_insercion.add_command(label="Insertar Artista", font=Fuente_Menus, command=AbrirSubVentanaInsertarArtista)
    submenu_mantenimiento_insercion.add_command(label="Insertar Canción", font=Fuente_Menus, command=AbrirSubVentanaInsertarCancion)
    menu_matenimiento.add_cascade(label="Insertar", font=Fuente_Menus, menu=submenu_mantenimiento_insercion)
    
    # Submenus de mantenimiento (Modificación)
    submenu_mantenimiento_modificacion = tk.Menu(menu_matenimiento, font=Fuente_Menus, tearoff=0)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Administrador", font=Fuente_Menus, command=AbrirSubVentanaModificarAdministrador)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Propietario", font=Fuente_Menus, command=AbrirSubVentanaModificarPropietario)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Playlist", font=Fuente_Menus, command=AbrirSubVentanaModificarPlaylist)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Género", font=Fuente_Menus, command=AbrirSubVentanaModificarGenero)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Album", font=Fuente_Menus, command=AbrirSubVentanaModificarAlbum)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Artista", font=Fuente_Menus, command=AbrirSubVentanaModificarArtista)
    submenu_mantenimiento_modificacion.add_command(label="Modificar Canción", font=Fuente_Menus, command=AbrirSubVentanaModificarCancion)
    menu_matenimiento.add_cascade(label="Modificar", font=Fuente_Menus, menu=submenu_mantenimiento_modificacion)

    # Submenus de mantenimiento (Consulta)
    submenu_mantenimiento_consulta = tk.Menu(menu_matenimiento, font=Fuente_Menus, tearoff=0)
    submenu_mantenimiento_consulta.add_command(label="Consultar Administrador", font=Fuente_Menus, command=AbrirSubVentanaBuscarAdministrador)
    submenu_mantenimiento_consulta.add_command(label="Consultar Propietario", font=Fuente_Menus, command=AbrirSubVentanaBuscarPropietario)
    submenu_mantenimiento_consulta.add_command(label="Consultar Playlist", font=Fuente_Menus, command=AbrirSubVentanaBuscarPlaylist)
    submenu_mantenimiento_consulta.add_command(label="Consultar Género", font=Fuente_Menus, command=AbrirSubVentanaBuscarGenero)
    submenu_mantenimiento_consulta.add_command(label="Consultar Album", font=Fuente_Menus, command=AbrirSubVentanaBuscarAlbum)
    submenu_mantenimiento_consulta.add_command(label="Consultar Artista", font=Fuente_Menus, command=AbrirSubVentanaBuscarArtista)
    submenu_mantenimiento_consulta.add_command(label="Consultar Canción", font=Fuente_Menus, command=AbrirSubVentanaBuscarCancion)
    menu_matenimiento.add_cascade(label="Consultar", font=Fuente_Menus, menu=submenu_mantenimiento_consulta)



    # Submenus de mantenimiento (Eliminacion)
    submenu_mantenimiento_eliminacion = tk.Menu(menu_matenimiento, font=Fuente_Menus, tearoff=0)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Administrador", font=Fuente_Menus, command=AbrirSubVentanaEliminarAdministrador)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Propietario", font=Fuente_Menus, command=AbrirSubVentanaEliminarPropietario)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Playlist", font=Fuente_Menus, command=AbrirSubVentanaEliminarPlaylist)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Género", font=Fuente_Menus, command=AbrirSubVentanaEliminarGenero)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Album", font=Fuente_Menus, command=AbrirSubVentanaEliminarAlbum)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Artista", font=Fuente_Menus, command=AbrirSubVentanaEliminarArtista)
    submenu_mantenimiento_eliminacion.add_command(label="Eliminar Canción", font=Fuente_Menus, command=AbrirSubVentanaEliminarCancion)
    menu_matenimiento.add_cascade(label="Eliminar", font=Fuente_Menus, menu=submenu_mantenimiento_eliminacion)




    # Menu para los reportes
    menu_reportes = tk.Menu(menu_principal, tearoff=0)
    menu_reportes.add_command(label="Reportar propietarios", font=Fuente_Menus, command=ReportarPropietario)
    menu_reportes.add_command(label="Reportar playlist", font=Fuente_Menus, command=AbrirSubVentanaReportarPlaylist)
    menu_reportes.add_command(label="Reportar generos", font=Fuente_Menus, command=ReportarGenero)
    menu_reportes.add_command(label="Reportar artistas", font=Fuente_Menus, command=AbrirSubVentanaReportarArtistas)
    menu_reportes.add_command(label="Reportar albumes", font=Fuente_Menus, command=AbrirSubVentanaReportarAlbum)
    menu_reportes.add_command(label="Reportar canciones", font=Fuente_Menus, command=AbrirSubVentanaReportarCanciones)
    menu_reportes.add_command(label="Reportar canción más reproducida", font=Fuente_Menus, command=ReportarCancionMasReproducida)
    menu_reportes.add_command(label="Reportar artista con más canciones", font=Fuente_Menus, command=ReportarArtistaMasCanciones)
    menu_reportes.add_command(label="Reportar album con más canciones", font=Fuente_Menus, command=ReportarAlbumMasCanciones)
    menu_reportes.add_command(label="Reportar genero más reproducido", font=Fuente_Menus, command=ReportarGeneroMasReproducido)
    menu_reportes.add_command(label="Reportar propietario con más playlist", font=Fuente_Menus, command=ReportarPropietarioMasPlaylist)
    menu_reportes.add_command(label="Reportar álbum más reproducido", font=Fuente_Menus, command=ReportarAlbumMasReproducido)
    menu_reportes.add_command(label="Reportar playlist con más canciones", font=Fuente_Menus, command=ReportarPlaylistMasCanciones)
    menu_reportes.add_command(label="Reportar genero con más artistas", font=Fuente_Menus, command=ReportarGeneroMasArtistas)
    menu_reportes.add_command(label="Reportar genero con más albumes", font=Fuente_Menus, command=ReportarGeneroMasAlbumes)
    menu_reportes.add_command(label="Reportar artistas con más albumes", font=Fuente_Menus, command=ReportarArtistaMasAlbumes)
    menu_reportes.add_command(label="Reportar álbum nunca reproducido", font=Fuente_Menus, command=ReportarAlbumNuncaReproducido)
    menu_reportes.add_command(label="Reportar artista nunca reproducido", font=Fuente_Menus, command=ReportarArtistanuncaReproducido)
    menu_reportes.add_command(label="Reportar propietario sin playlist", font=Fuente_Menus, command=ReportarPropietarioSinPlaylist)
    menu_reportes.add_command(label="Reportar cancion nunca reproducida", font=Fuente_Menus, command=ReportarCancionNuncaReproducida)
    
    menu_principal.add_cascade(label="Reportes", menu=menu_reportes, font=Fuente_Menus)






    # Menu para la pagos
    menu_facturacion = tk.Menu(menu_principal, tearoff=0)
    if(administrador == False):
        menu_facturacion.add_command(label="Facturación", font=Fuente_Menus, command=AbrirSubVentanaFacturacionPropietario)
        menu_facturacion.add_command(label="Descuentos", font=Fuente_Menus, state="disabled", command=AbrirSubVentanaDescuentos)
    else:
        menu_facturacion.add_command(label="Facturación", font=Fuente_Menus, command=AbrirSubVentanaFacturacionAdministrador)
        menu_facturacion.add_command(label="Descuentos", font=Fuente_Menus, command=AbrirSubVentanaDescuentos)
    
    menu_principal.add_cascade(label="Pagos", menu=menu_facturacion, font=Fuente_Menus)

    # Menu para el reproductor
    menu_reproductor = tk.Menu(menu_principal, tearoff=0)
    menu_reproductor.add_command(label="Cargar canciones", font=Fuente_Menus, command=CargarCanciones)
    menu_reproductor.add_command(label="Reproducir", font=Fuente_Menus, command=Reproducir)
    menu_reproductor.add_command(label="Siguiente", font=Fuente_Menus, command=Sigueinte)
    menu_reproductor.add_command(label="Anterior", font=Fuente_Menus, command=Anterior)
    menu_reproductor.add_command(label="Detener", font=Fuente_Menus, command=Pausar)
    menu_principal.add_cascade(label="Reproductor", menu=menu_reproductor, font=Fuente_Menus)

    # Menu para los acerca de
    menu_acerca_de = tk.Menu(menu_principal, tearoff=0)
    menu_acerca_de.add_command(label="Acerca de", font=Fuente_Menus, command=SubVentanaAcercaDe)
    menu_principal.add_cascade(label="Acerca de", menu=menu_acerca_de, font=Fuente_Menus)

    # Menu para los contactos
    menu_contactos = tk.Menu(menu_principal, tearoff=0)
    menu_contactos.add_command(label="Contactenos", font=Fuente_Menus, command=SubVentanaContacto)
    menu_principal.add_cascade(label="Contacto", menu=menu_contactos, font=Fuente_Menus)
    

    menu_salir = tk.Menu(menu_principal, tearoff=0)
    menu_salir.add_command(label="Salir", font=Fuente_Menus, command=Salir)
    menu_principal.add_cascade(label="Salir", menu=menu_salir, font=Fuente_Menus)
    # Asociar la barra de menú con la ventana principal
    VentanaMenu.config(menu=menu_principal) 

    # Para los botones
    # Imagenes

    imagen_musica = tk.PhotoImage(file="musica.png")
    imagen_musica = imagen_musica.subsample(7)

    imagen_genero = tk.PhotoImage(file="genero.png")
    imagen_genero = imagen_genero.subsample(7)

    imagen_artistas = tk.PhotoImage(file="artistas.png")
    imagen_artistas = imagen_artistas.subsample(7)

    imagen_playlist = tk.PhotoImage(file="playlist.png")
    imagen_playlist = imagen_playlist.subsample(7)

    imagen_albumes = tk.PhotoImage(file="albumes.png")
    imagen_albumes = imagen_albumes.subsample(7)

    imagen_album = tk.PhotoImage(file="album.png")
    imagen_album = imagen_album.subsample(7)

    imagen_canciones = tk.PhotoImage(file="canciones.png")
    imagen_canciones = imagen_canciones.subsample(7)

    imagen_usuarios = tk.PhotoImage(file="usuarios.png")
    imagen_usuarios = imagen_usuarios.subsample(7)

    imagen_administradores = tk.PhotoImage(file="admin.png")
    imagen_administradores = imagen_administradores.subsample(7)

    imagen_propietarios = tk.PhotoImage(file="propietarios.png")
    imagen_propietarios = imagen_propietarios.subsample(7)

    imagen_pagos = tk.PhotoImage(file="pagos.png")
    imagen_pagos = imagen_pagos.subsample(7)

    imagen_facturacion = tk.PhotoImage(file="facturacion.png")
    imagen_facturacion = imagen_facturacion.subsample(7)

    imagen_descuento = tk.PhotoImage(file="descuento.png")
    imagen_descuento = imagen_descuento.subsample(7)

    imagen_cargar_canciones = tk.PhotoImage(file="cargar_canciones.png")
    imagen_cargar_canciones = imagen_cargar_canciones.subsample(7)

    imagen_reproducir = tk.PhotoImage(file="reproducir.png")
    imagen_reproducir = imagen_reproducir.subsample(7)

    imagen_siguiente = tk.PhotoImage(file="siguiente.png")
    imagen_siguiente = imagen_siguiente.subsample(7)

    imagen_anterior = tk.PhotoImage(file="anterior.png")
    imagen_anterior = imagen_anterior.subsample(7)

    imagen_detener = tk.PhotoImage(file="detener.png")
    imagen_detener = imagen_detener.subsample(7)

    imagen_insertar = tk.PhotoImage(file="insertar.png")
    imagen_insertar = imagen_insertar.subsample(7)

    imagen_modificar = tk.PhotoImage(file="modificar.png")
    imagen_modificar = imagen_modificar.subsample(7)

    imagen_buscar = tk.PhotoImage(file="buscar.png")
    imagen_buscar = imagen_buscar.subsample(7)

    imagen_eliminar = tk.PhotoImage(file="eliminar.png")
    imagen_eliminar = imagen_eliminar.subsample(7)

    
    # Crear los botones
    boton_principal_musica = tk.Button(VentanaMenu, text="MÚSICA", image=imagen_musica, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesMusica)
    boton_genero = tk.Button(VentanaMenu, text="Genero Musical", image=imagen_genero, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesSecundariosGenero)
    boton_artistas = tk.Button(VentanaMenu, text="Artistas", image=imagen_artistas, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesSecundariosArtistas)
    boton_playlist = tk.Button(VentanaMenu, text="Playlist", image=imagen_playlist, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesSecundariosPlaylist)

    boton_principal_albumes = tk.Button(VentanaMenu, text="ALBUMES", image=imagen_albumes, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesAlbumes)
    boton_album = tk.Button(VentanaMenu, text="Album", image=imagen_album, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesSecundariosAlbum)
    boton_canciones = tk.Button(VentanaMenu, text="Canciones", image=imagen_canciones, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesSecundariosCanciones)

    boton_principal_usuarios = tk.Button(VentanaMenu, text="USUARIOS", image=imagen_usuarios, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesUsuarios)
    boton_administradores = tk.Button(VentanaMenu, text="Administradores", image=imagen_administradores, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesSecundariosAdministradores)
    boton_propietarios = tk.Button(VentanaMenu, text="Propietarios", image=imagen_propietarios, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesSecundariosPropietarios)

    boton_principal_pagos = tk.Button(VentanaMenu, text="PAGOS", image=imagen_pagos, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=MostrarOcultarBotonesPagos)
    boton_facturacion = tk.Button(VentanaMenu, text="Facturación", image=imagen_facturacion, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_descuento = tk.Button(VentanaMenu, text="Descuento", image=imagen_descuento, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=AbrirSubVentanaDescuentos)

    boton_cargar_cancion = tk.Button(VentanaMenu, text="Cargar Canciones", image=imagen_cargar_canciones, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=CargarCanciones)
    boton_reproducir_cancion = tk.Button(VentanaMenu, text="Reproducir", image=imagen_reproducir, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=Reproducir)
    boton_siguiente_cancion = tk.Button(VentanaMenu, text="Siguiente", image=imagen_siguiente, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=Sigueinte)
    boton_anterior_cancion = tk.Button(VentanaMenu, text="Anterior", image=imagen_anterior, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=Anterior)
    boton_detener_cancion = tk.Button(VentanaMenu, text="Detener", image=imagen_detener, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones, command=Pausar)

    boton_musica_insertar = tk.Button(VentanaMenu, text="Insertar", image=imagen_insertar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_musica_modificar = tk.Button(VentanaMenu, text="Modificar", image=imagen_modificar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_musica_buscar = tk.Button(VentanaMenu, text="Buscar", image=imagen_buscar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_musica_eliminar = tk.Button(VentanaMenu, text="Eliminar", image=imagen_eliminar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)

    boton_albumes_insertar = tk.Button(VentanaMenu, text="Insertar", image=imagen_insertar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_albumes_modificar = tk.Button(VentanaMenu, text="Modificar", image=imagen_modificar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_albumes_buscar = tk.Button(VentanaMenu, text="Buscar", image=imagen_buscar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_albumes_eliminar = tk.Button(VentanaMenu, text="Eliminar", image=imagen_eliminar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)

    boton_usuarios_insertar = tk.Button(VentanaMenu, text="Insertar", image=imagen_insertar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_usuarios_modificar = tk.Button(VentanaMenu, text="Modificar", image=imagen_modificar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_usuarios_buscar = tk.Button(VentanaMenu, text="Buscar", image=imagen_buscar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)
    boton_usuarios_eliminar = tk.Button(VentanaMenu, text="Eliminar", image=imagen_eliminar, compound="top", bg=color_bg, border=0, fg=Color_Fuentes, font=Fuente_Botones)

    label_bienvenida = tk.Label(VentanaMenu, text="Bienvenido", font=Fuente_Titulo, fg=Color_Fuentes, bg=color_bg)

    # Dibujar label
    label_bienvenida.grid(row=0, column=3)


    # Dibujar botones en pantalla
    # Botones musica
    boton_principal_musica.grid(row=2, column=0)
    boton_genero.grid(row=2, column=1)
    boton_artistas.grid(row=3, column=1)
    boton_playlist.grid(row=4, column=1)

    boton_musica_insertar.grid(row=2, column=2)
    boton_musica_modificar.grid(row=3, column=2)
    boton_musica_buscar.grid(row=4, column=2)
    boton_musica_eliminar.grid(row=5, column=2)






    # Botones usuarios 
    boton_principal_usuarios.grid(row=2, column=6)
    boton_administradores.grid(row=2, column=7)
    boton_propietarios.grid(row=3, column=7)

    boton_usuarios_insertar.grid(row=2, column=8)
    boton_usuarios_modificar.grid(row=3, column=8)
    boton_usuarios_buscar.grid(row=4, column=8)
    boton_usuarios_eliminar.grid(row=5, column=8)








    # Botones albumes
    boton_principal_albumes.grid(row=6, column=0)
    boton_album.grid(row=6, column=1)
    boton_canciones.grid(row=7, column=1)

    boton_albumes_insertar.grid(row=6, column=2)
    boton_albumes_modificar.grid(row=7, column=2)
    boton_albumes_buscar.grid(row=8, column=2)
    boton_albumes_eliminar.grid(row=9, column=2)



    # Botones reproductor
    boton_cargar_cancion.grid(row=2, column=3)
    boton_reproducir_cancion.grid(row=3, column=3)
    boton_siguiente_cancion.grid(row=4, column=3)
    boton_anterior_cancion.grid(row=5, column=3)
    boton_detener_cancion.grid(row=6, column=3)





    # Botones pagos
    boton_principal_pagos.grid(row=6, column=6)
    boton_facturacion.grid(row=6, column=7)
    boton_descuento.grid(row=7, column=7)



    # Para configurar las columnas
    VentanaMenu.grid_columnconfigure(0, weight=1)
    VentanaMenu.grid_columnconfigure(1, weight=1)
    VentanaMenu.grid_columnconfigure(2, weight=1)
    VentanaMenu.grid_columnconfigure(3, weight=1)
    VentanaMenu.grid_columnconfigure(4, weight=1)
    VentanaMenu.grid_columnconfigure(5, weight=1)
    VentanaMenu.grid_columnconfigure(6, weight=1)
    VentanaMenu.grid_columnconfigure(7, weight=1)
    VentanaMenu.grid_columnconfigure(8, weight=1)
    VentanaMenu.grid_columnconfigure(9, weight=1)

    

    # Para configurar las filas
    VentanaMenu.grid_rowconfigure(0, weight=1)
    VentanaMenu.grid_rowconfigure(1, weight=1)
    VentanaMenu.grid_rowconfigure(2, weight=1)
    VentanaMenu.grid_rowconfigure(3, weight=1)
    VentanaMenu.grid_rowconfigure(4, weight=1)
    VentanaMenu.grid_rowconfigure(5, weight=1)
    VentanaMenu.grid_rowconfigure(6, weight=1)
    VentanaMenu.grid_rowconfigure(7, weight=1)
    VentanaMenu.grid_rowconfigure(8, weight=1)
    VentanaMenu.grid_rowconfigure(9, weight=1)



    # Ocultar los botones 
    boton_genero.grid_remove()
    boton_artistas.grid_remove()
    boton_administradores.grid_remove()
    boton_album.grid_remove()
    boton_artistas.grid_remove()
    boton_canciones.grid_remove()
    boton_descuento.grid_remove()
    boton_facturacion.grid_remove()
    boton_propietarios.grid_remove()
    boton_playlist.grid_remove()


    boton_musica_insertar.grid_remove()
    boton_musica_modificar.grid_remove()
    boton_musica_buscar.grid_remove()
    boton_musica_eliminar.grid_remove()

    boton_albumes_insertar.grid_remove()
    boton_albumes_modificar.grid_remove()
    boton_albumes_buscar.grid_remove()
    boton_albumes_eliminar.grid_remove()

    boton_usuarios_insertar.grid_remove()
    boton_usuarios_modificar.grid_remove()
    boton_usuarios_buscar.grid_remove()
    boton_usuarios_eliminar.grid_remove()


    if(administrador == False):
        menu_matenimiento.entryconfigure(0, state=tk.DISABLED)
        menu_matenimiento.entryconfigure(1, state=tk.DISABLED)
        menu_matenimiento.entryconfigure(3, state=tk.DISABLED)        
        
        boton_musica_insertar.configure(state=tk.DISABLED)
        boton_musica_modificar.configure(state=tk.DISABLED)
        boton_musica_eliminar.configure(state=tk.DISABLED)

        boton_albumes_insertar.configure(state=tk.DISABLED)
        boton_albumes_modificar.configure(state=tk.DISABLED)
        boton_albumes_eliminar.configure(state=tk.DISABLED)

        boton_usuarios_insertar.configure(state=tk.DISABLED)
        boton_usuarios_modificar.configure(state=tk.DISABLED)
        boton_usuarios_eliminar.configure(state=tk.DISABLED)

        boton_descuento.configure(state=tk.DISABLED)
        
        boton_facturacion.configure(command=AbrirSubVentanaFacturacionPropietario)
    else:
        boton_facturacion.configure(command=AbrirSubVentanaFacturacionAdministrador)
















    VentanaMenu.mainloop()

def Salir():
    VentanaMenu.destroy()
    VentanaInicial()

######################################################################################################################################################################################################################################################################################################################

# Ventana Principal (Inicio Sesion)
# Funciones de la ventana principal (Inicio Sesion)

def VentanaInicial():
    global VentanaInicio 
    global txtBox_codigo
    global labelError
    VentanaInicio = tk.Tk()
        


    # Configuracion de VentanaInicio
    VentanaInicio.state("zoomed")
    VentanaInicio.title("Ventana Principal")
    VentanaInicio.configure(bg="black")
    # Fuentes
    Fuente_Titulo = font.Font(weight="bold", family="Arial", size="14")
    Fuente_Textos = font.Font(weight="bold", family="Arial", size="10")
    Fuente_Botones = font.Font(weight="bold", family="Arial", size="11")
    Color_Fuentes = "White"
    color_bg = "black" 
    Estilos = {"bg":"black"}


    # Establecer objetos de la VentanaInicio
    # Botones
    bnt_administrador = tk.Button(VentanaInicio, text="Administrador", font=Fuente_Botones, fg=Color_Fuentes, bg=color_bg, border=0, command=SacarDatosAdministrador)
    bnt_propietario = tk.Button(VentanaInicio, text="Propietario", font=Fuente_Botones, fg=Color_Fuentes, bg=color_bg, border=0, command=SacarDatosPropietario)
    # Labels
    label1 = tk.Label(VentanaInicio, text="Ventana Inicial", font=Fuente_Titulo, fg=Color_Fuentes)
    label2 = tk.Label(VentanaInicio, text="Ingrese su codigo: ", font=Fuente_Titulo, fg=Color_Fuentes)
    label3 = tk.Label(VentanaInicio, text="Seleccione su rol: ", font=Fuente_Titulo, fg=Color_Fuentes)
    labelError = tk.Label(VentanaInicio, text="", font=Fuente_Titulo)
    # Imagenes
    imagen1 = PhotoImage(file="inicio3.png")
    imagen1 = imagen1.subsample(2)
    Imagen = tk.Label(VentanaInicio, image=imagen1, border=0)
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
