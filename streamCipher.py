import random


def clave_a_semilla(clave: str) -> int:
    semilla = 0
    factor = 131
    modulo = 2**32
    for caracter in clave:
        semilla = (semilla * factor + ord(caracter)) % modulo
    return semilla


def generar_keystream(clave: str, longitud: int) -> bytes:
    rng = random.Random(clave_a_semilla(clave))

    salida = bytearray(longitud)
    for i in range(longitud):
        salida[i] = rng.randrange(0, 256)

    return bytes(salida)


def aplicar_xor(datos1: bytes, datos2: bytes) -> bytes:
    resultado = bytearray(len(datos1))
    for i in range(len(datos1)):
        resultado[i] = datos1[i] ^ datos2[i]

    return bytes(resultado)


def cifrar(mensaje: str, clave: str) -> bytes:
    mensaje_bytes = mensaje.encode("utf-8")
    keystream = generar_keystream(clave, len(mensaje_bytes))
    mensaje_cifrado = aplicar_xor(mensaje_bytes, keystream)
    return mensaje_cifrado


def descifrar(mensaje_cifrado: bytes, clave: str) -> str:
    keystream = generar_keystream(clave, len(mensaje_cifrado))
    mensaje_bytes = aplicar_xor(mensaje_cifrado, keystream)
    return mensaje_bytes.decode("utf-8")


## INICIO

clave = "uvg-2026"

mensaje1 = "Gabo"
cifrado1 = cifrar(mensaje1, clave)
descifrado1 = descifrar(cifrado1, clave)

print("Ejemplo 1")
print("Clave:", clave)
print("Texto plano:", mensaje1)
print("Texto cifrado (hex):", cifrado1.hex())
print("Texto descifrado:", descifrado1)
print()

mensaje2 = "Hola esto es una prueba."
cifrado2 = cifrar(mensaje2, clave)
descifrado2 = descifrar(cifrado2, clave)

print("Ejemplo 2")
print("Clave:", clave)
print("Texto plano:", mensaje2)
print("Texto cifrado (hex):", cifrado2.hex())
print("Texto descifrado:", descifrado2)
print()

clave3 = "clave-distinta"
mensaje3 = "Mensaje con espacios 123"
cifrado3 = cifrar(mensaje3, clave3)
descifrado3 = descifrar(cifrado3, clave3)

print("Ejemplo 3")
print("Clave:", clave3)
print("Texto plano:", mensaje3)
print("Texto cifrado (hex):", cifrado3.hex())
print("Texto descifrado:", descifrado3)
