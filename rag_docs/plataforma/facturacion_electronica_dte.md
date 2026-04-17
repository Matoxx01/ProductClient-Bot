# Facturación electrónica y DTE

El modelo de ventas incluye soporte para documentos tributarios y campos de DTE, con foco en trazabilidad local.

## Tipos de documento en ventas

- `boleta` (Boleta Electrónica)
- `factura` (Factura Electrónica)
- `ticket` (Boleta/ticket operacional)

## Campos DTE en la venta

- `folio_dte`
- `track_id_sii`
- `estado_sii`
- `xml_dte`
- `pdf_dte`
- Datos de cliente: RUT, nombre, dirección, comuna, giro

## Qué se observa en la app

- El detalle y ticket muestran `folio_dte` cuando existe.
- La configuración de empresa incluye dirección y datos tributarios (usados para documentos).
- En las vistas revisadas, la venta POS se crea por defecto como `ticket`.

## Notas importantes

- La estructura de datos está preparada para DTE.
- La integración completa de emisión/aceptación SII no aparece explícita en los controladores revisados.

## Facturación comercial del servicio ProductBiss (portal)

- Plan Eternal: boleta electrónica por pago único.
- Plan Full: boleta electrónica mensual.