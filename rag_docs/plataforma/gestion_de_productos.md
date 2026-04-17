# Gestión de productos

La gestión de productos separa **catálogo maestro** (`Producto`) de datos por sucursal (`ProductoSucursal`: precio, stock, estado).

## Estructura funcional

- `Categoria` y `SubCategoria` para organización.
- `Producto` con nombre, SKU/código, descripción, imagen.
- `ProductoSucursal` con precio, stock, stock mínimo y activo/inactivo.

## Operaciones disponibles

- Listado filtrado por categoría, estado y búsqueda.
- Crear y editar producto con categoría/subcategoría por texto.
- Manejo de imagen por carga o URL.
- Eliminar producto (si tiene ventas, se inactiva en vez de borrar).
- Importar productos desde Excel.
- Exportar productos a Excel.
- Descargar plantilla oficial de importación.

## Reglas relevantes

- SKU/código único por cliente en catálogo maestro.
- Stock bajo cuando `stock <= stock_minimo`.
- En importación:
  - SKU obligatorio.
  - Para producto nuevo: nombre, categoría y precio obligatorios.
  - Devuelve resumen de creados/actualizados/errores por fila.