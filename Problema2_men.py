# 1. MÓDULO (Función para calcular el precio final)
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Aplica un 15% de descuento si el producto pertenece a la categoría objetivo
    y su precio base supera el umbral establecido.
    """
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# 2. MATRIZ DE PRODUCTOS
# Formato de cada fila: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Hamburguesa Artesanal", "Comida Rápida", 28000],
    ["Perro Caliente Especial", "Comida Rápida", 18000],
    ["Bandeja Paisa", "Plato Fuerte", 35000],
    ["Churrasco", "Plato Fuerte", 42000],
    ["Limonada de Coco", "Bebidas", 12000],
    ["Brownie con Helado", "Postres", 15000],
]

# Parámetros de la promoción (puedes ajustarlos según prefieras)
CATEGORIA_PROMOCION = "Comida Rápida"
UMBRAL_PRECIO = 20000

# 3. PROCESAMIENTO Y SALIDA
print(
    f"--- MENÚ CON PROMOCIÓN (15% dto. en '{CATEGORIA_PROMOCION}' mayores a ${UMBRAL_PRECIO:,}) ---\n"
)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Llamada a la función para obtener el precio final
    precio_final = calcular_precio_final(
        categoria, precio_base, CATEGORIA_PROMOCION, UMBRAL_PRECIO
    )

    print(
        f"Producto: {nombre:<25} | Precio base: ${precio_base:>8,.0f} | Precio final: ${precio_final:>8,.0f}"
    )
