# ================================
# ARCHIVO: servicios/gestor_archivos.py
# ================================
# ✔ Se MOVIÓ la lógica de lectura de archivos desde el dashboard
# ✔ Se agruparon funciones relacionadas con archivos
# ✔ Se usan métodos estáticos para no depender de instancias
# ✔ Principio de RESPONSABILIDAD ÚNICA

import os

class GestorArchivos:

    @staticmethod
    def mostrar_codigo(ruta_script):
        # ANTES: función suelta en el dashboard
        # AHORA: método de un servicio especializado
        ruta_absoluta = os.path.abspath(ruta_script)
        try:
            with open(ruta_absoluta, 'r') as archivo:
                codigo = archivo.read()
                print(f"\n--- Código de {ruta_script} ---\n")
                print(codigo)
                return codigo
        except FileNotFoundError:
            print("El archivo no se encontró.")
        except Exception as e:
            print(f"Ocurrió un error: {e}")
        return None

    @staticmethod
    def obtener_subcarpetas(ruta):
        # ANTES: lógica repetida dentro del menú
        # AHORA: centralizada y reutilizable
        return [f.name for f in os.scandir(ruta) if f.is_dir()]

    @staticmethod
    def obtener_scripts(ruta):
        # Filtra únicamente archivos .py
        return [f.name for f in os.scandir(ruta)
                if f.is_file() and f.name.endswith('.py')]
