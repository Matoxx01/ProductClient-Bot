# FAQ de caja

## ¿Qué es apertura de caja?
Es el registro inicial del efectivo con que parte la jornada, con este se inicia la jornada.

## ¿Puede haber varias cajas abiertas?
En la lógica revisada se controla una caja abierta por sucursal.

## ¿Qué se calcula al cerrar?
Total de ventas, total por medios de pago, monto esperado en efectivo y diferencia de cierre.

## ¿Qué diferencia muestra el cierre?
`monto_final - (monto_inicial + ventas_efectivo)`.

## ¿Qué pasa si no hay caja abierta?
Se muestra advertencia y no permite cerrar/vender según flujo.

## ¿El historial de caja filtra por usuario?
Sí, para cajero se limita a sus propias cajas.