# Ejercicio Stream Cipher

Repositorio académico con la implementación de un *Stream Cipher* básico en Python.
Se genera un keystream con un PRNG simple y luego se cifra/descifra aplicando XOR.

Link repo: https://github.com/gabrielpaz2003/Ejercicio_StreamCipher.git

-----------------------------------------------------------------------

## Descripción

El objetivo del ejercicio es entender la idea general detrás de un stream cipher:

- Generar un keystream a partir de una clave (seed)
- Cifrar haciendo XOR entre el mensaje y el keystream
- Descifrar repitiendo el mismo proceso (XOR con el mismo keystream)

Restricción:
No se usan librerías criptográficas. Para este ejercicio se utiliza únicamente el módulo estándar `random`.

-----------------------------------------------------------------------

## Estructura del Proyecto

EJERCICIO_STREAMCIPHER/
│
├── streamCipher.py
├── tests.py
└── README.md

-----------------------------------------------------------------------

## Parte 1: Implementación

En `streamCipher.py` se implementan estas funciones:

- `clave_a_semilla(clave: str) -> int`
- `generar_keystream(clave: str, longitud: int) -> bytes`
- `aplicar_xor(datos1: bytes, datos2: bytes) -> bytes`
- `cifrar(mensaje: str, clave: str) -> bytes`
- `descifrar(mensaje_cifrado: bytes, clave: str) -> str`

El ciphertext se muestra en hexadecimal usando `cifrado.hex()` para facilitar la lectura.

-----------------------------------------------------------------------

## Parte 2: Análisis de Seguridad

**2.1 Variación de la clave (¿Qué sucede cuando cambia la clave utilizada para generar el keystream?)**  
Si cambio la clave, cambia la semilla y por lo tanto cambia el keystream. En la práctica esto hace que el texto cifrado salga distinto aunque el mensaje sea el mismo. Para mí esto tiene sentido porque el “patrón” de bytes que se mezcla con el mensaje ya no es igual.

**2.2 Reutilización del keystream (¿Qué riesgos existen si se reutiliza el mismo keystream para cifrar mensajes diferentes?)**  
El problema es que si uso la misma clave varias veces, puedo terminar usando el mismo keystream para mensajes del mismo tamaño. Si alguien intercepta dos textos cifrados hechos con el mismo keystream, puede combinarlos con XOR y elimina el keystream, quedándose con una relación entre los dos textos planos. No da el mensaje completo de una vez, pero sí filtra información y patrones.

**2.3 Longitud del keystream (¿Cómo afecta la longitud del keystream a la seguridad del cifrado?)**  
Si el keystream fuera más corto que el mensaje, no se podría cifrar todo bien. Y si lo que se hace es “repetir” el keystream para completar, aparecen patrones repetidos y eso vuelve el cifrado más fácil de atacar. En este ejercicio el keystream se genera con el mismo tamaño del mensaje en bytes.

**2.4 Consideraciones prácticas (¿Qué consideraciones tendría en un entorno real? Mencione al menos 3)**  
En un entorno real no usaría `random` porque no está pensado para seguridad. También usaría un nonce/IV por mensaje para evitar reutilizar el mismo keystream con la misma clave. Y además agregaría una forma de verificar integridad, porque con XOR alguien puede modificar el ciphertext y el sistema no se entera.

-----------------------------------------------------------------------

## Parte 3: Validación y Pruebas

### 3.1 Ejemplos de Entrada/Salida

Ejemplo 1  
Clave: uvg-2026  
Texto plano: Gabo  
Texto cifrado (hex): 7fd4039e  
Texto descifrado: Gabo

Ejemplo 2  
Clave: uvg-2026  
Texto plano: Hola esto es una prueba.  
Texto cifrado (hex): 7fd4039ec9056ef4ac29cfeca592dc20a6f671d25d1addecbb  
Texto descifrado: Hola esto es una prueba.

Ejemplo 3  
Clave: clave-distinta  
Texto plano: Mensaje con espacios 123  
Texto cifrado (hex): a653a58142b9a2046cc7801ebc684d9efeca702fb4155b3b  
Texto descifrado: Mensaje con espacios 123

### 3.2 Pruebas Unitarias

El archivo tests.py cubre los Unit Test para este ejercicio.

-----------------------------------------------------------------------

## Prompt utilizado

1) Ayúdame a revisar las funciones que programé para el ejercicio de Stream Ciphers. Me gustaría que tomes el rol de un catedrático de último año de universidad del curso Cifrado de la Información y que, si consideras que hay un área de mejora, me des feedback.

2) Ayúdame a redactar de manera correcta la Parte 2 (Análisis de Seguridad) del ejercicio de Stream Cipher. Revisa que no haya faltas de ortografía, que el texto sea claro y que use un lenguaje sencillo, como de estudiante universitario.
