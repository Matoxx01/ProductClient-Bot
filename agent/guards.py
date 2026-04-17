import re

# Columnas globalmente bloqueadas - nunca se incluyen en ninguna SELECT
BLOCKED_COLUMNS = {
    "password", "token", "mp_subscription_id", "mp_extra_subscription_id",
    "mp_customer_email", "session_data", "xml_dte", "pdf_dte"
}

# Tablas que requieren filtro por id_cliente
TENANT_TABLES = {
    "venta", "ventaitem", "producto", "producto_sucursal",
    "categoria", "subcategoria", "sucursal", "usuario",
    "caja", "empresa_cliente", "historial_sucursales"
}

# Tablas de solo sistema (no exponer a usuarios finales)
SYSTEM_TABLES = {
    "auth_group", "auth_group_permissions", "auth_permission",
    "auth_user", "auth_user_groups", "auth_user_user_permissions",
    "django_admin_log", "django_content_type", "django_migrations",
    "django_session", "mainpage_historyia", "blog_post",
    "blog_categoria", "blog_mailstosubscribers", "clave"
}

def validate_query(sql: str, id_cliente: int) -> tuple[bool, str]:
    """
    Validates safely the intent of an SQL query before execution.
    Returns a tuple (is_valid: bool, error_msg: str).
    """
    sql_lower = sql.lower()

    # 1. Require SELECT only
    if not sql_lower.strip().startswith("select"):
        return False, "Operación no permitida. Solo puedes ejecutar sentencias SELECT."
        
    for statement in ["insert", "update", "delete", "drop", "alter", "truncate", "create", "grant", "revoke"]:
        if re.search(r'\b' + statement + r'\b', sql_lower):
            return False, f"Operación bloqueada. Sentencias {statement.upper()} están prohibidas."

    # 2. Block system tables
    for system_table in SYSTEM_TABLES:
        if re.search(r'\b' + system_table + r'\b', sql_lower):
            return False, "Acceso denegado a tablas del sistema de forma directa."
            
    # 3. Block sensitive columns
    for column in BLOCKED_COLUMNS:
        if re.search(r'\b' + column + r'\b', sql_lower):
            return False, f"Prohibido solicitar columnas sensibles ({column})."

    # 4. Check that tenant tables are filtered by the id_cliente
    for tenant_table in TENANT_TABLES:
        if re.search(r'\b' + tenant_table + r'\b', sql_lower):
            # very naive check indicating if id_cliente appears in query
            if "id_cliente" not in sql_lower or str(id_cliente) not in sql_lower:
                return False, f"Se requiere explícitamente filtrar por id_cliente = {id_cliente} cuando se consulta la tabla {tenant_table}."

    return True, "OK"
