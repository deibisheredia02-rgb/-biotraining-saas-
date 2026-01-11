"""
Configuración de base de datos con SQLAlchemy
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from config.settings import settings
import logging

logger = logging.getLogger(__name__)

# Engine de SQLAlchemy
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    echo=settings.DEBUG
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos
Base = declarative_base()


def get_db() -> Session:
    """
    Generador de sesiones de base de datos.
    Uso:
        db = next(get_db())
        try:
            # usar db
        finally:
            db.close()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_database():
    """Inicializar base de datos (crear tablas)"""
    logger.info("Inicializando base de datos...")
    try:
        # Importar todos los modelos aquí para que SQLAlchemy los registre
        from models import user, campaign, workflow
        
        # Crear todas las tablas
        Base.metadata.create_all(bind=engine)
        logger.info("✓ Base de datos inicializada correctamente")
    except Exception as e:
        logger.error(f"✗ Error al inicializar base de datos: {e}")
        raise


def drop_all_tables():
    """Eliminar todas las tablas (solo para desarrollo)"""
    if not settings.DEBUG:
        raise Exception("No se puede eliminar tablas en producción")
    
    logger.warning("Eliminando todas las tablas...")
    Base.metadata.drop_all(bind=engine)
    logger.warning("✓ Tablas eliminadas")
