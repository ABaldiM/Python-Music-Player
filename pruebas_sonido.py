import pygame as pg
import time

diccionario_canciones = {1:"99",2:"104",3:"3",4:"4"}



def next(valor):
    cancion_sigueinte = ""
    for llave in diccionario_canciones:
        if(diccionario_canciones[llave] == valor):
            cancion_sigueinte = diccionario_canciones[llave + 1]
            pg.mixer.init()
            pg.mixer.music.load(cancion_sigueinte + ".mp3")
            pg.mixer.music.play()
            break
    
    


def previous(valor):
    cancion_sigueinte = ""
    for llave in diccionario_canciones:
        if(diccionario_canciones[llave] == valor):
            cancion_sigueinte = diccionario_canciones[llave - 1]
            pg.mixer.init()
            pg.mixer.music.load(cancion_sigueinte + ".mp3")
            pg.mixer.music.play()
            break




def reproducir():
    pg.mixer.init()
    pg.mixer.music.load("99.mp3")
    pg.mixer.music.play()
    time.sleep(20)
    next("1")
    time.sleep(20)
    previous("2")

reproducir()