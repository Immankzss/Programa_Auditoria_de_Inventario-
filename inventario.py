"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Centro: UDR Aguachica
Estudiante: Emmanuel Jośe Cardoza Castro

Problema 3: Auditoría de inventario - Cálculo de cantidad exacta a pedir

Este programa analiza los articulos de un inventario. Para cada uno verifica si la cantidad disponible es menor al stock mínimo y, de ser así, calcula cuántas unidades es necesario solicitar para completar el inventario.
"""


def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """
    Esta función revisa si un artículo tiene menos unidades de las necesarias. Si el stock es menor al mínimo, calcula cuántas unidades se deben pedir para completar la cantidad requerida.

    Parámetros:
        stock_actual: Cantidad de unidades disponibles.
        stock_minimo: Cantidad mínima que se debe mantener.

    Retorna:
        int: número de unidades que se deben pedir (0 si el stock actual es
        suficiente, es decir, mayor o igual al mínimo).
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir


def necesita_reabastecimiento(cantidad_pedido):
    """
    Esta función verifica si es necesario hacer un pedido para un articulo. Si la cantidad a pedir es mayor que cero, significa que el articulo necesita ser reabastecido.

    Parámetros:
        cantidad_pedido (int): cantidad de unidades que se deben pedir.

    Retorna:
        bool: True si es necesario reabastecer el articulo, o False si no hace falta realizar ningún pedido.
    """
    return cantidad_pedido > 0


def generar_informe(inventario):
    """
    Esta función recorre todos los arituclos del inventario y calcula cuántas unidades se deben pedir de cada uno. Al final, reúne la información en una lista para generar el informe.

    Parámetros:
        inventario (list): Lista con los datos de los artículos.
        Cada elemento tiene el formato:
        [codigo, nombre, stock_actual, stock_minimo]

    Retorna:
        list: lista de tuplas con el código, nombre y la cantidad que se debe pedir de cada artículo.
    """
    informe = [] # Lista donde se guardará el resultado final

    for articulo in inventario: # Recorre cada artículo del inventario
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_pedido(stock_actual, stock_minimo) # Calcula cuántas unidades se necesitan pedir

        informe.append((codigo, nombre, cantidad)) # Guarda la información en el informe

    return informe


def mostrar_informe(informe):
    """
    Imprime en pantalla el informe final de pedidos: código, nombre
    del artículo y cantidad exacta a solicitar, además del total de
    artículos que requieren pedido.

    Parámetros:
        informe (list): Lista con el código, nombre y cantidad a pedir de cada articulo
    """
    print("=" * 55)
    print(" INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'Código':<10}{'Artículo':<25}{'Cant. a pedir':>15}")
    print("-" * 55)

    total_articulos_a_pedir = 0

    for codigo, nombre, cantidad in informe:
        print(f"{codigo:<10}{nombre:<25}{cantidad:>15}")
        if necesita_reabastecimiento(cantidad):
            total_articulos_a_pedir += 1

    print("-" * 55)
    print(f"Total de artículos que requieren pedido: {total_articulos_a_pedir}")
    print("=" * 55)


def main():
    """
    Función principal: Esta es la función principal del programa. Aquí se crea el inventario con los articulos y se ejecutan las funciones para generar y mostrar el informe final
    """
    # Lista con los datos de los artículos del inventario.
    # Formato: [Código, Nombre, Stock actual, Stock mínimo]

    inventario = [
        ["A001", "Teclado mecánico",      8,  15],
        ["A002", "Mouse inalámbrico",    22,  10],
        ["A003", "Monitor 24 pulgadas",   3,   5],
        ["A004", "Disco SSD 1TB",        12,  12],
        ["A005", "Cable HDMI 2m",         4,  20],
        ["A006", "Webcam Full HD",       15,   8],
    ]

    informe_final = generar_informe(inventario) # Generar el informe con las cantidades que se deben pedir
    mostrar_informe(informe_final) # Muestra el informe en pantalla

# Ejecuta la función principal cuando se inicia  el programa
if __name__ == "__main__":
    main()