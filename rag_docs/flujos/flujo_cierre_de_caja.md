# Flujo: cierre de caja

1. Abrir pantalla de cierre de caja.
2. Sistema carga resumen:
   - monto inicial
   - ventas del día
   - desglose por método de pago
   - monto esperado en efectivo
3. Cajero cuenta efectivo físico e ingresa monto final.
4. (Opcional) agrega observaciones.
5. Confirmar cierre.
6. Sistema recalcula ventas asociadas y guarda:
   - `monto_final`
   - `fecha_cierre`
   - `diferencia`
   - estado `cerrada`
7. Redirige a historial de cajas.

## Resultado esperado

- Caja cerrada con cuadratura registrada.