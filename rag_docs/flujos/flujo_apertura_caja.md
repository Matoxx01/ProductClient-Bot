# Flujo: apertura de caja

1. Ingresar al módulo de caja (`ventas:caja` o `ventas:caja/abrir`).
2. Verificar que no exista una caja abierta en la sucursal.
3. Ingresar monto inicial de efectivo.
4. Confirmar apertura.
5. Sistema crea registro de caja en estado `abierta`.
6. Se habilita la operación de ventas (si configuración exige caja abierta).

## Resultado esperado

- Caja activa para la sucursal.
- Mensaje de confirmación con monto inicial.