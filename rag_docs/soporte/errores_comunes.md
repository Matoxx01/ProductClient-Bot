# Errores comunes

## Ventas

### "Debes abrir la caja antes de realizar ventas"
- **Causa:** configuración exige caja abierta.
- **Acción:** abrir caja y reintentar venta.

### "No hay productos en la venta"
- **Causa:** carrito vacío al procesar.
- **Acción:** agregar al menos un producto.

### "Producto no encontrado"
- **Causa:** ID/código no existe o no está disponible.
- **Acción:** verificar catálogo y sucursal.

### "No se puede editar una venta anulada"
- **Causa:** intento de cambiar pago en venta anulada.
- **Acción:** solo editar ventas activas/completadas.

## Caja

### "No hay una caja abierta"
- **Causa:** intento de cerrar/operar caja inexistente.
- **Acción:** abrir caja primero.

## Usuarios

### "Usuario y contraseña son obligatorios"
- **Causa:** datos incompletos al crear usuario.
- **Acción:** completar ambos campos.

### "El usuario X ya existe"
- **Causa:** username duplicado.
- **Acción:** usar nombre de usuario distinto.

## Inventario / importación

### "El archivo debe ser un Excel (.xlsx)"
- **Causa:** formato no válido.
- **Acción:** cargar archivo Excel compatible.

### "Fila N: El SKU es obligatorio"
- **Causa:** fila sin SKU.
- **Acción:** completar SKU por cada producto.

### "Fila N: Precio inválido"
- **Causa:** precio no numérico/formato incorrecto.
- **Acción:** corregir valor de precio.

## Cliente / sucursales

### "Error de conexión"
- **Causa:** falla de red contra backend remoto.
- **Acción:** validar internet y volver a intentar.

### "Has alcanzado el límite de sucursales de tu plan"
- **Causa:** cupo base+extra agotado.
- **Acción:** liberar cupos o ampliar plan/cupos extra.