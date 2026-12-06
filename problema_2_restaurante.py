# ==============================================================================
# Nombre del estudiante: Santiago José Pacheco Romero
# Identificación: 1042250909
# Grupo: 213022_6
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# Asignatura: Fundamentos de Programación (Código: 213022) - Fase 5 (POA)
# ==============================================================================
# Problema 2:
# Un restaurante gestiona su menú mediante una matriz con el siguiente formato:
#   [Nombre del producto, Categoría, Precio base]
#
# Requisitos:
#   - Matriz con al menos 6 productos pertenecientes a diferentes categorías.
#   - Función que calcule el precio final de un producto.
#   - Aplicar un 15 % de descuento a los productos que:
#       1 Pertenezcan a una categoría objetivo previamente definida, Y
#       2 Tengan un precio base mayor a un umbral establecido.
#   - Mantener el precio base si no se cumplen las condiciones.
#   - Mostrar nombre del producto, precio base y precio final.
# ==============================================================================

from typing import List, Tuple, Union

# Índices de columna de la matriz del menú
COL_NOMBRE: int = 0
COL_CATEGORIA: int = 1
COL_PRECIO_BASE: int = 2

# Parámetros de la promoción
CATEGORIA_OBJETIVO: str = "Platos Fuertes"
UMBRAL_PRECIO: float = 30000.0
PORCENTAJE_DESCUENTO: float = 0.15  # 15 %


def crear_menu() -> List[List[Union[str, float]]]:
    """
    Inicializa y retorna la matriz del menú del restaurante con 8 productos
    distribuidos en tres categorías diferentes.

    Formato por fila: [Nombre del producto, Categoría, Precio base (COP)].

    Returns:
        List[List[Union[str, float]]]: Matriz bidimensional del menú.
    """
    return [
        ["Bandeja Paisa", "Platos Fuertes", 38000.0],       # Cumple categoría y > 30.000 -> Aplica 15 %
        ["Salmón a la Plancha", "Platos Fuertes", 46000.0], # Cumple categoría y > 30.000 -> Aplica 15 %
        ["Pasta Alfredo", "Platos Fuertes", 30000.0],       # Límite exacto (== 30.000) -> NO aplica
        ["Hamburguesa Clásica", "Platos Fuertes", 25000.0], # Categoría sí, precio <= 30.000 -> NO aplica
        ["Pechuga Gratinada", "Platos Fuertes", 34000.0],   # Cumple categoría y > 30.000 -> Aplica 15 %
        ["Limonada de Coco", "Bebidas", 12000.0],           # Otra categoría -> NO aplica
        ["Vino Tinto Reserva", "Bebidas", 65000.0],         # Precio > 30.000, otra categoría -> NO aplica
        ["Tiramisú Artesanal", "Postres", 18000.0],         # Otra categoría -> NO aplica
    ]


def calcular_precio_final(
    categoria: str,
    precio_base: float,
    categoria_objetivo: str = CATEGORIA_OBJETIVO,
    umbral_precio: float = UMBRAL_PRECIO,
    porcentaje_descuento: float = PORCENTAJE_DESCUENTO,
) -> Tuple[float, bool]:
    """
    Calcula el precio final de un producto verificando las condiciones de la promoción.

    Aplica el descuento únicamente cuando la categoría coincide con la categoría
    objetivo (sin distinguir mayúsculas/minúsculas) Y el precio base es estrictamente
    mayor al umbral establecido.

    Args:
        categoria (str): Categoría a la que pertenece el producto.
        precio_base (float): Precio base del producto en pesos (>= 0).
        categoria_objetivo (str): Categoría elegible para la promoción.
        umbral_precio (float): Precio mínimo que debe superarse (> umbral).
        porcentaje_descuento (float): Fracción de descuento (ej. 0.15 para 15 %).

    Returns:
        Tuple[float, bool]: Tupla con (precio_final, aplico_promocion).

    Raises:
        ValueError: Si el precio base o el umbral son negativos.
    """
    if precio_base < 0 or umbral_precio < 0:
        raise ValueError("El precio base y el umbral deben ser valores no negativos.")

    cumple_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    cumple_precio = precio_base > umbral_precio

    if cumple_categoria and cumple_precio:
        descuento = precio_base * porcentaje_descuento
        precio_final = precio_base - descuento
        return precio_final, True

    return precio_base, False


def mostrar_informe_promocion(
    menu: List[List[Union[str, float]]],
    categoria_objetivo: str = CATEGORIA_OBJETIVO,
    umbral_precio: float = UMBRAL_PRECIO,
) -> None:
    """
    Recorre la matriz del menú, calcula el precio final de cada producto mediante
    la función calcular_precio_final y muestra un informe tabulado en consola.

    Args:
        menu (List[List[Union[str, float]]]): Matriz de productos del restaurante.
        categoria_objetivo (str): Categoría a la que aplica la promoción.
        umbral_precio (float): Precio base umbral para activar el 15 % de descuento.
    """
    print("=" * 86)
    print("        RESTAURANTE – GESTIÓN DE MENÚ Y APLICACIÓN DE PROMOCIÓN (15 %)")
    print("=" * 86)
    print(f"  Categoría objetivo : {categoria_objetivo}")
    print(f"  Umbral de precio   : > ${umbral_precio:,.0f} COP")
    print(f"  Descuento aplicado : {PORCENTAJE_DESCUENTO * 100:.0f} %")
    print("-" * 86)
    print(
        f"  {'#':<3} | {'Producto':<22} | {'Categoría':<15} | "
        f"{'Precio Base':>12} | {'Precio Final':>12} | {'Promo':<6}"
    )
    print("-" * 86)

    total_productos_promo = 0
    ahorro_total = 0.0

    for indice, fila in enumerate(menu, start=1):
        nombre = str(fila[COL_NOMBRE])
        categoria = str(fila[COL_CATEGORIA])
        precio_base = float(fila[COL_PRECIO_BASE])

        precio_final, aplico_promo = calcular_precio_final(
            categoria=categoria,
            precio_base=precio_base,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
        )

        etiqueta_promo = "Sí" if aplico_promo else "No"
        if aplico_promo:
            total_productos_promo += 1
            ahorro_total += precio_base - precio_final

        print(
            f"  {indice:<3} | {nombre:<22} | {categoria:<15} | "
            f"${precio_base:>11,.0f} | ${precio_final:>11,.0f} | {etiqueta_promo:<6}"
        )

    print("-" * 86)
    print(f"  Total de productos evaluados     : {len(menu)}")
    print(f"  Productos con promoción (15 %)   : {total_productos_promo}")
    print(f"  Ahorro acumulado en promoción    : ${ahorro_total:,.0f} COP")
    print("=" * 86)


def ejecutar_pruebas() -> None:
    """
    Ejecuta pruebas unitarias automatizadas para verificar casos normales
    y casos borde de la lógica de descuento.
    """
    # Caso 1: Cumple categoría y precio > umbral -> aplica 15 %
    precio, promo = calcular_precio_final("Platos Fuertes", 40000.0, "Platos Fuertes", 30000.0)
    assert precio == 34000.0 and promo is True, "Error en caso con descuento aplicable"

    # Caso 2: Caso borde -> precio exactamente igual al umbral (NO es mayor)
    precio, promo = calcular_precio_final("Platos Fuertes", 30000.0, "Platos Fuertes", 30000.0)
    assert precio == 30000.0 and promo is False, "Error en límite exacto del umbral"

    # Caso 3: Precio mayor al umbral pero categoría distinta -> NO aplica
    precio, promo = calcular_precio_final("Bebidas", 65000.0, "Platos Fuertes", 30000.0)
    assert precio == 65000.0 and promo is False, "Error en categoría distinta"

    # Caso 4: Categoría correcta pero precio inferior al umbral -> NO aplica
    precio, promo = calcular_precio_final("Platos Fuertes", 25000.0, "Platos Fuertes", 30000.0)
    assert precio == 25000.0 and promo is False, "Error en precio por debajo del umbral"

    print("\n  [OK] Pruebas unitarias y casos borde verificados correctamente.")


def main() -> None:
    """Punto de entrada principal del programa."""
    menu_restaurante = crear_menu()
    mostrar_informe_promocion(menu_restaurante)
    ejecutar_pruebas()


if __name__ == "__main__":
    main()
