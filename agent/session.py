from typing import Dict, Any

class SessionManager:
    """
    An interface to simulate session management holding context.
    Strands Agents handles messages, but we hold additional context about who we talk to.
    """
    def __init__(self):
        # We hold ongoing sessions by a unique session_id (which could map to the conversational thread UI)
        self.sessions: Dict[str, Dict[str, Any]] = {}

    def get_or_create_session(self, session_id: str) -> Dict[str, Any]:
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "id_cliente": None,
                "nombre_cliente": None,
                "sucursales": [],
                "authenticated": False,
                "conversation_history": []
            }
        return self.sessions[session_id]

    def set_client(self, session_id: str, id_cliente: int, nombre_cliente: str):
        session = self.get_or_create_session(session_id)
        session["id_cliente"] = id_cliente
        session["nombre_cliente"] = nombre_cliente
        session["authenticated"] = True

    def get_client_id(self, session_id: str) -> int | None:
        return self.get_or_create_session(session_id).get("id_cliente")

    def is_authenticated(self, session_id: str) -> bool:
        return self.get_or_create_session(session_id).get("authenticated", False)

# Global memory state
session_manager = SessionManager()
