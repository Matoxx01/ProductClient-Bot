def build_sales_report_query(id_cliente: int, start_date: str = None, end_date: str = None, id_sucursal: list = None, limit: int = 50) -> tuple[str, dict]:
    """
    Constructs a safe query for sales reports respecting the tenant isolation.
    """
    query = "SELECT * FROM venta WHERE id_cliente = :id_cliente"
    params = {"id_cliente": id_cliente}
    
    if start_date:
        query += " AND fecha_creacion >= :start_date"
        params["start_date"] = start_date
        
    if end_date:
        query += " AND fecha_creacion <= :end_date"
        params["end_date"] = end_date
        
    if id_sucursal:
        # Simplification for single/multiple branches
        if isinstance(id_sucursal, list):
            placeholders = []
            for i, suc in enumerate(id_sucursal):
                key = f"suc_{i}"
                placeholders.append(f":{key}")
                params[key] = suc
            if placeholders:
                query += f" AND id_sucursal IN ({','.join(placeholders)})"
        else:
            query += " AND id_sucursal = :id_sucursal"
            params["id_sucursal"] = id_sucursal
            
    query += " ORDER BY fecha_creacion DESC LIMIT :limit"
    params["limit"] = limit
    
    return query, params
