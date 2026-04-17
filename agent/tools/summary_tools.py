from strands.tools import tool
from db.connection import execute_read_only_query
import json

@tool
def get_client_summary(id_cliente: int) -> str:
    """
    Descripción: Retorna un resumen rápido del estado del negocio del cliente.
    Sirve para mostrar aperturas de caja o resumen en un vistazo.
    
    Args:
        id_cliente: ID del cliente actual.
    """
    try:
        # Example multiple queries
        res_ventas = execute_read_only_query("SELECT COUNT(*) as v_count, SUM(total) as v_sum FROM venta WHERE id_cliente = :c AND DATE(fecha_creacion) = CURDATE()", {"c": id_cliente})
        res_caja = execute_read_only_query("SELECT estado FROM caja WHERE id_cliente = :c ORDER BY id DESC LIMIT 1", {"c": id_cliente})
        res_sucursales = execute_read_only_query("SELECT count(*) as s_count FROM sucursal WHERE id_cliente = :c AND activo = 1", {"c": id_cliente})
        
        return json.dumps({
            "ventas_hoy": res_ventas[0] if res_ventas else None,
            "ultima_caja": res_caja[0] if res_caja else None,
            "sucursales_activas": res_sucursales[0].get('s_count') if res_sucursales else 0
        }, default=str)
    except Exception as e:
        return f"Error ejecutando get_client_summary: {str(e)}"


@tool
def get_low_stock_alert(id_cliente: int, id_sucursal: int = None) -> str:
    """
    Descripción: Lista productos cuyo stock actual es menor o igual al stock_minimo para el cliente en sesión.
    
    Args:
        id_cliente: ID del cliente actual.
        id_sucursal: Opcional. ID de la sucursal específica a revisar. 
    """
    sql = """
        SELECT p.nombre, p.sku, ps.stock, ps.stock_minimo, s.nombre as nombre_sucursal
        FROM producto_sucursal ps
        JOIN producto p ON ps.id_producto = p.id
        JOIN sucursal s ON ps.id_sucursal = s.id
        WHERE ps.id_cliente = :id_cliente AND ps.stock <= ps.stock_minimo
    """
    params = {"id_cliente": id_cliente}
    if id_sucursal:
        sql += " AND ps.id_sucursal = :id_sucursal"
        params["id_sucursal"] = id_sucursal
        
    try:
        results = execute_read_only_query(sql, params)
        if not results:
            return "El inventario se encuentra sano. Ningún producto está bajo el stock mínimo."
        
        return json.dumps(results[:20], default=str) # Limit items so Context Windows isn't blocked out
    except Exception as e:
        return f"Error leyendo alertas de inventario: {str(e)}"
