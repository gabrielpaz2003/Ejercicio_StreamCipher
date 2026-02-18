import unittest

from streamCipher import generar_keystream, cifrar, descifrar


class TestStreamCipher(unittest.TestCase):
    def test_descifrar_recupera_mensaje(self):
        clave = "uvg-2026"
        mensaje = "Hola esto es una prueba."
        cifrado = cifrar(mensaje, clave)
        resultado = descifrar(cifrado, clave)
        self.assertEqual(resultado, mensaje)

    def test_keystream_es_deterministico(self):
        clave = "uvg-2026"
        ks1 = generar_keystream(clave, 32)
        ks2 = generar_keystream(clave, 32)
        self.assertEqual(ks1, ks2)

    def test_clave_distinta_cambia_resultado(self):
        mensaje = "Mensaje con espacios 123"
        cifrado1 = cifrar(mensaje, "uvg-2026")
        cifrado2 = cifrar(mensaje, "clave-distinta")
        self.assertNotEqual(cifrado1, cifrado2)

    def test_longitud_ciphertext_igual_a_plaintext_en_bytes(self):
        clave = "uvg-2026"
        mensaje = "Gabo"
        cifrado = cifrar(mensaje, clave)
        self.assertEqual(len(cifrado), len(mensaje.encode("utf-8")))



unittest.main()
