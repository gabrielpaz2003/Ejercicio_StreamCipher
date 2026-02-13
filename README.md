A# Ejercicio Stream Cipher (Keystream)

Repositorio académico con un avance del ejercicio de *Stream Cipher* enfocado en la generación de **keystream** (sección 1.1) usando un generador de números pseudoaleatorios (PRNG) básico en Python.

Link repo: `https://github.com/gabrielpaz2003/Ejercicio_StreamCipher.git`

-----------------------------------------------------------------------

## Descripción

Este avance implementa la parte inicial del ejercicio: generar un **keystream** a partir de una clave (*seed*), cumpliendo con:

- Uso de un PRNG básico
- Aceptar una clave como parámetro de inicialización
- Generar un keystream de longitud igual o mayor al mensaje a cifrar
- Ser determinístico: la misma clave produce el mismo keystream
Restricción:
No se utilizan librerías criptográficas. Para este avance se usa únicamente el módulo estándar `random`.

-----------------------------------------------------------------------

## Estructura del Proyecto

EJERCICIO_STREAMCIPHER/
│
├── keystream.py
└── README.md

-----------------------------------------------------------------------

## Implementación del Keystream (Avance 1.1)

El archivo `keystream.py` incluye las funciones:

- `clave_a_semilla(clave: str) -> int`
  Convierte la clave en un entero reproducible (sin librerías adicionales).

- `generar_keystream(clave: str, longitud: int) -> bytes`
  Genera una secuencia de bytes pseudoaleatoria usando `random.Random(seed)`.

Para verificar el determinismo, se puede generar el keystream dos veces con la misma clave y comprobar que el resultado sea igual.

-----------------------------------------------------------------------

## Conceptos Aplicados

- Semilla (*seed*) como punto de partida del PRNG
- Determinismo (reproducibilidad) en generación de secuencias
- Representación del keystream como bytes (0–255)

-----------------------------------------------------------------------

## Cómo Ejecutar

Desde consola:

python keystream.py

La salida esperada puede variar según la clave, pero debe cumplir que:
- El keystream se genera con la longitud indicada
- La comparación de determinismo resulte `True` cuando se usa la misma clave

-----------------------------------------------------------------------

## Pendiente (para completar el ejercicio más adelante)

- Cifrado y descifrado con XOR usando el keystream
- Pruebas con mensajes reales y diferentes longitudes
- Análisis básico (por ejemplo, por qué no se debe reutilizar el mismo keystream)

-----------------------------------------------------------------------

## Autor

Gabriel Paz González
Universidad del Valle de Guatemala
2026
