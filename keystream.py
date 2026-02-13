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


## INICIO
    
clave = "uvg-2026"
keystream1 = generar_keystream(clave, 16)

print("Keystream 16 bytes:", list(keystream1))
