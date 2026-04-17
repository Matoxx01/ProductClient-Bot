from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import settings
import urllib.parse

def get_db_url() -> str:
    # URL Encode password in case it contains special characters
    password = urllib.parse.quote_plus(settings.db_password)
    return f"mysql+pymysql://{settings.db_user}:{password}@{settings.db_host}:{settings.db_port}/{settings.db_name}"

# create engine with connection pooling and a brief recycle time for typical MySQL setups
engine = create_engine(
    get_db_url(),
    pool_recycle=3600,
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db_session():
    """Generator to yield a database session safely."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def execute_read_only_query(query: str, params: dict = None) -> list[dict]:
    """
    Executes a direct raw SQL query and fetches results as a list of dicts.
    Useful for generic agent SQL queries.
    """
    from sqlalchemy import text
    
    with engine.connect() as conn:
        stmt = text(query)
        result = conn.execute(stmt, params or {})
        
        # safely convert to dicts
        try:
            return [dict(mapping) for mapping in result.mappings().all()]
        except Exception:
            return []
