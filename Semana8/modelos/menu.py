# ================================
# ARCHIVO: modelos/menu.py
# ================================
# ✔ Se creó este archivo NUEVO
# ✔ Se movió la definición de las unidades del menú
# ✔ Se separa la estructura de datos de la lógica del programa
# ✔ Aplica ABSTRACCIÓN (modelo de datos)

class Menu:
    def __init__(self):
        # Antes: este diccionario estaba dentro del dashboard
        # Ahora: se encapsula dentro de una clase modelo
        self.unidades = {
            '1': 'Unidad 1',
            '2': 'Unidad 2'
        }
