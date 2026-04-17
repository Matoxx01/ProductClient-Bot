import unittest
from agent.guards import validate_query

class TestGuards(unittest.TestCase):
    def setUp(self):
        self.id_cliente = 42

    def test_valid_query(self):
        sql = "SELECT id, total FROM venta WHERE id_cliente = 42 AND estado = 'completada'"
        valid, msg = validate_query(sql, self.id_cliente)
        self.assertTrue(valid)

    def test_missing_id_cliente(self):
        sql = "SELECT * FROM venta WHERE estado = 'completada'"
        valid, msg = validate_query(sql, self.id_cliente)
        self.assertFalse(valid)
        self.assertIn("filtrar por id_cliente", msg.lower())

    def test_blocked_column(self):
        sql = "SELECT id, password FROM usuario WHERE id_cliente = 42"
        valid, msg = validate_query(sql, self.id_cliente)
        self.assertFalse(valid)
        self.assertIn("columnas sensibles (password)", msg.lower())

    def test_system_table(self):
        sql = "SELECT * FROM auth_user"
        valid, msg = validate_query(sql, self.id_cliente)
        self.assertFalse(valid)
        self.assertIn("tablas del sistema", msg.lower())

    def test_dml_blocked(self):
        # We also need the id_cliente here mostly, but it should fail on UPDATE anyway
        sql = "UPDATE venta SET total = 0 WHERE id_cliente = 42"
        valid, msg = validate_query(sql, self.id_cliente)
        self.assertFalse(valid)
        self.assertIn("solo puedes", msg.lower())

if __name__ == '__main__':
    unittest.main()
