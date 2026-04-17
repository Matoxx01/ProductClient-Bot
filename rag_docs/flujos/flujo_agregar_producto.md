# Flujo: agregar producto

1. Ir a gestión de productos (dashboard).
2. Completar nombre, SKU, categoría (obligatoria) y precio/stock.
3. (Opcional) agregar subcategoría, descripción e imagen.
4. Guardar producto.
5. Sistema crea:
   - registro maestro `Producto`
   - registro `ProductoSucursal` con precio, stock, stock mínimo y estado.
6. Si SKU ya existe para el cliente, muestra error.

## Variante masiva (Excel)

1. Descargar plantilla.
2. Completar filas.
3. Importar archivo.
4. Sistema crea/actualiza según SKU y devuelve resumen con errores por fila.