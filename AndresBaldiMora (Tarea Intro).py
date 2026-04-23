"""
1.	Escriba una función, que tome un número y genere una cadena con todos los números primos anteriores a el número, inclusive el mismo número si cumple ser primo. El parámetro debe ser entero y positivo
a.	Ej 15 =>23571113
"""

def Primos(numero):
    for numeros in range(2, numero):
        if(numero % numeros == 0):
            return False
    return True

def PrimoCadena(numero):
    numero = abs(numero)
    cadena = ""
    if(type(numero) == int):        
        if(numero < 2):
            print(numero)
        else:
            for numeros in range(2, numero + 1):
                if(Primos(numeros) == True):
                    cadena += str(numeros)
            print(cadena)
    else:
        print("Parametro Incorrecto")

#PrimoCadena(80)

"""
2.	Escriba una función que recibe una cadena y cuenta la cantidad de dígitos primos que tiene. Validar que la cadena sea de números
a.	Ejemplo 
        23456789123334567 => 10
"""

def CantidadPrimosCadena(cadena):
    if(type(cadena) == str):
        for caracter in range(len(cadena)):
            temp = "".join(cadena[caracter])
            if(temp.isdigit() == False):
                return "La cadena tiene que ser completamente de digitos"
        contador = 0
        for caracter in cadena:
            if(Primos(int(caracter)) == True):
                contador += 1
        return contador
    else:
        return "Parametro Incorrecto"

#print(CantidadPrimosCadena("8897512366685799312513"))

"""
3.	Escriba una función que recibe una cadena de números(solo números, valida). Cambiar todos los dígitos primos por una p
a.	Ejemplo 
                               2548610891255548610 => pp48610891pppp48610
"""

def CambiarP(cadena):
    if(type(cadena) == str):
        for caracter in range(len(cadena)):
            temp = "".join(cadena[caracter])
            if(temp.isdigit() == False):
                return "La cadena tiene que ser completamente de digitos"

        for caracter in range(len(cadena)):
            temp = "".join(cadena[caracter])
            if(Primos(int(temp)) == True):
                cadena = cadena[:caracter] + "p" + cadena[caracter + 1:]
        
        return cadena  
    else:
        return "Parametro Incorrecto"

#print(CambiarP("11211111"))