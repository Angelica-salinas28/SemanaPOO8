# ================================
# ARCHIVO: main.py
# ================================
# ✔ Se convirtió en el PUNTO DE ENTRADA del sistema
# ✔ Se eliminó lógica pesada
# ✔ Solo coordina modelos y servicios
# ✔ Mejora claridad y organización

import os
from modelos.menu import Menu                # NUEVO
from servicios.gestor_archivos import GestorArchivos
from servicios.ejecutor_scripts import EjecutorScripts

def mostrar_menu():
    # ANTES: unidades estaban definidas aquí
    # AHORA: se obtienen desde el modelo Menu
    ruta_base = os.path.dirname(__file__)
    menu = Menu()

    while True:
        print("\nMenu Principal - Dashboard")
        for key, value in menu.unidades.items():
            print(f"{key} - {value}")
        print("0 - Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == '0':
            print("Saliendo del programa...")
            break
        elif opcion in menu.unidades:
            ruta_unidad = os.path.join(ruta_base, menu.unidades[opcion])
            mostrar_submenu(ruta_unidad)
        else:
            print("Opción inválida.")

def mostrar_submenu(ruta_unidad):
    # ANTES: os.scandir directamente aquí
    # AHORA: se delega al GestorArchivos
    subcarpetas = GestorArchivos.obtener_subcarpetas(ruta_unidad)

    while True:
        print("\nSubmenú")
        for i, carpeta in enumerate(subcarpetas, 1):
            print(f"{i} - {carpeta}")
        print("0 - Volver")

        opcion = input("Seleccione una carpeta: ")

        if opcion == '0':
            break
        try:
            carpeta = subcarpetas[int(opcion) - 1]
            mostrar_scripts(os.path.join(ruta_unidad, carpeta))
        except:
            print("Opción inválida.")

def mostrar_scripts(ruta_subcarpeta):
    scripts = GestorArchivos.obtener_scripts(ruta_subcarpeta)

    while True:
        print("\nScripts disponibles")
        for i, script in enumerate(scripts, 1):
            print(f"{i} - {script}")
        print("0 - Volver")
        print("9 - Menú principal")

        opcion = input("Seleccione un script: ")

        if opcion == '0':
            break
        if opcion == '9':
            return

        try:
            script = scripts[int(opcion) - 1]
            ruta_script = os.path.join(ruta_subcarpeta, script)

            if GestorArchivos.mostrar_codigo(ruta_script):
                ejecutar = input("¿Ejecutar script? (1=Sí / 0=No): ")
                if ejecutar == '1':
                    EjecutorScripts.ejecutar_script(ruta_script)

            input("\nPresione Enter para continuar...")
        except:
            print("Opción inválida.")

# Punto de entrada del programa
if __name__ == "__main__":
    mostrar_menu()

