import random

def xor_cipher():
    mensaje = input("Ingrese el texto: ")
    llave = [random.randint(0, 1) for _ in range(len(mensaje))]
    cifrado = ""

    for i in range(len(mensaje)):
        codigo = ord(mensaje[i])
        nuevo_codigo = codigo ^ llave[i]
        cifrado += chr(nuevo_codigo)

    descifrado = ""
    for i in range(len(cifrado)):
        codigo = ord(cifrado[i])
        original = codigo ^ llave[i]
        descifrado += chr(original)

    print("Llave:", llave)
    print("Cifrado:", cifrado)
    print("Original:", descifrado)

xor_cipher()