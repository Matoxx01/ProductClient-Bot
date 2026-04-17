# Sucursales y usuarios

ProductBiss maneja dos capas de acceso: **cliente** (cuenta comercial) y **usuario interno** (operación POS).

## Flujo de sucursales

1. Login de cliente contra servicio remoto.
2. Validación de plan.
3. Selección o creación de sucursal.
4. Persistencia local de sucursal elegida.
5. Verificación de inicio (usuarios internos + configuración empresa).

## Límites por plan (portal)

- `free`: 1 sucursal base.
- `full`: 3 sucursales base.
- `eternal`: 4 sucursales base.
- Se pueden sumar sucursales extra (portal de cuenta).

## Usuarios internos del POS

- Modelo `Usuario` con roles:
  - `admin`: administración completa.
  - `cajero`: operación restringida.
- Datos por usuario: nombre, email, teléfono, activo, id_cliente, id_sucursal.
- CRUD de usuarios vía AJAX para administradores.

## Permisos operativos

- Solo admin puede anular ventas.
- Solo admin accede a dashboard/reportes y mantenimiento de productos/categorías.
- Cajero opera ventas/caja según restricciones.