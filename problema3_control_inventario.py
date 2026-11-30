# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Ángel Gabriel Caro Caro
# Problema 3: Reabastecimiento de inventario
# ==============================================================================

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo según su stock actual
    y su stock mínimo requerido.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario e imprime el nombre de cada artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("=" * 62)
    print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'CÓDIGO':<10} {'ARTÍCULO':<24} {'CANTIDAD A PEDIR':>18}")
    print("-" * 62)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<10} {nombre:<24} {cantidad_pedir:>12} unidades")

    print("=" * 62)


def main():
    # Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Óptico Inalámbrico", 35, 25],
        ["ART-003", "Monitor LED 24 Pulgadas", 5, 10],
        ["ART-004", "Memoria USB 64 GB", 18, 18],
        ["ART-005", "Audífonos Diadema Mic", 4, 15]
    ]

    generar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()
