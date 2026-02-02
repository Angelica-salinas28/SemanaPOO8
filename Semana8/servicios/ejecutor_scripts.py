# ================================
# ARCHIVO: servicios/ejecutor_scripts.py
# ================================
# ✔ Se MOVIÓ la lógica de ejecución de scripts
# ✔ Se separa la ejecución del menú
# ✔ Mejora mantenimiento y pruebas
# ✔ Compatible con Windows y Linux

import os
import subprocess

class EjecutorScripts:

    @staticmethod
    def ejecutar_script(ruta_script):
        # ANTES: esta lógica estaba mezclada con el menú
        # AHORA: se ejecuta desde un servicio dedicado
        try:
            if os.name == 'nt':  # Windows
                subprocess.Popen(['cmd', '/k', 'python', ruta_script])
            else:  # Linux / macOS
                subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
        except Exception as e:
            print(f"Error al ejecutar el script: {e}")
