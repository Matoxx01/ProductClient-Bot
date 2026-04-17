# Introducción a ProductBiss

ProductBiss es un sistema POS de escritorio construido con **Django + Electron** para gestionar ventas, inventario, caja, usuarios y reportes en comercios.

## Qué resuelve

- Venta rápida por nombre o código de barras.
- Control de productos, stock y categorías.
- Apertura/cierre de caja con trazabilidad.
- Dashboard con métricas y reportes exportables.
- Soporte de trabajo local con sincronización a nube.
- Gestión multi-sucursal y usuarios por rol.

## Arquitectura funcional (alto nivel)

1. **App escritorio (Electron):** interfaz principal para cajero/admin.
2. **Backend local (Django):** lógica de ventas, caja, productos, usuarios y configuración.
3. **Sincronización:** cola local para subir/bajar cambios a servicios remotos.
4. **Portal web ProductBiss:** planes, cuenta y gestión comercial (suscripción, cupos de sucursales).

## Módulos principales

- **Ventas:** POS, historial, detalle, anulación, reimpresión.
- **Caja:** apertura, cierre e historial.
- **Productos:** CRUD, categorías/subcategorías, importación/exportación Excel.
- **Dashboard/Reportes:** KPIs, gráficos, exportación Excel/PDF.
- **Usuarios:** roles Administrador/Cajero y permisos.
- **Configuración:** empresa, IVA, impresora, atajos, stock.