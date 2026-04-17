# Módulo de caja

El módulo de caja controla apertura, operación y cierre diario por sucursal.

## Funciones principales

- Ver estado actual de caja.
- Abrir caja con monto inicial.
- Cerrar caja con conteo final de efectivo.
- Ver historial de cajas.
- Desglose por método de pago (efectivo, débito, crédito, transferencia).

## Lógica de apertura

1. Valida que no exista caja abierta en la sucursal.
2. Registra usuario, sucursal y monto inicial.
3. Marca estado como `abierta`.

## Lógica de cierre

1. Obtiene caja abierta de la sucursal.
2. Recalcula ventas asociadas (`completada`).
3. Calcula `total_ventas`, `total_efectivo`, `total_tarjeta`.
4. Registra `monto_final`, `fecha_cierre`, notas y estado `cerrada`.
5. Calcula diferencia: `monto_final - (monto_inicial + total_efectivo)`.

## Datos que muestra al cerrar

- Monto inicial.
- Ventas del día.
- Cantidad de ventas.
- Monto esperado en efectivo.
- Diferencia (sobrante/faltante).