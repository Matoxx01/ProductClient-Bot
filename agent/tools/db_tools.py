from strands.tools import tool
from db.connection import execute_read_only_query
from db.query_builder import build_sales_report_query
from agent.guards import validate_query
import json

@tool
def query_database(sql: str, id_cliente: int) -> str:
    """
    Ejecuta una consulta SQL SELECT de solo lectura en la base de datos de ProductBiss.
    
    ESQUEMA DE BASE DE DATOS (BD RELEVANTE):
    - producto (id, id_cliente, nombre, codigo, descripcion, categoria_id)
    - producto_sucursal (id, id_producto, id_cliente, id_sucursal, stock, stock_minimo, precio) -> Usa esta tabla para montos o stock.
    - venta (id, id_cliente, total, fecha_creacion, id_sucursal, tipo_documento)
    - ventaitem (id, id_venta, id_producto, cantidad, precio_unitario, subtotal)
    
    IMPORTANTE: Asegúrate de siempre usar las tablas correctas en singular (ej: "producto", "venta"). Siempre debes incluir el filtro de id_cliente.
    
    Args:
        sql: La instrucción SQL SELECT a ejecutar. Debe tener cuidado en escapar strings y siempre incluir un filtro WHERE id_cliente = {id_cliente}.
        id_cliente: El ID del cliente obtenido de la sesión (no lo preguntes).
    """
    is_valid, error_msg = validate_query(sql, id_cliente)
    if not is_valid:
        return f"Error de seguridad: {error_msg}"
        
    try:
        results = execute_read_only_query(sql)
        if not results:
            return "No hay resultados para esta consulta."
        return json.dumps(results, default=str)
    except Exception as e:
        return f"Error ejecutando consulta: {str(e)}"

@tool
def get_sales_report(id_cliente: int, start_date: str = None, end_date: str = None, id_sucursal: list[int] = None) -> str:
    """
    Descripción: Genera reporte de ventas por rango de fechas, sucursal.
    
    Args:
        id_cliente: ID del cliente actual.
        start_date: Fecha de inicio opcional formato YYYY-MM-DD.
        end_date: Fecha fin opcional formato YYYY-MM-DD.
        id_sucursal: Lista opcional de IDs de sucursales a filtrar.
    """
    query, params = build_sales_report_query(id_cliente, start_date, end_date, id_sucursal)
    
    try:
        results = execute_read_only_query(query, params)
        if not results:
            return "No hay ventas registradas para esos parámetros."
        
        # Summary calculations to make it easier for the LLM
        total_ventas = sum([v.get("total", 0) for v in results])
        recuento = len(results)
        
        report = {
            "total_monto": total_ventas,
            "cantidad_ventas": recuento,
            "detalle_top_5": results[:5] 
        }
        return json.dumps(report, default=str)
    except Exception as e:
        return f"Error generando reporte de ventas: {str(e)}"
