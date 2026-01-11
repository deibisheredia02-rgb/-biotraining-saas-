"""
Modelo de Workflow (integración con n8n)
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base


class Workflow(Base):
    """Modelo de Workflow de n8n"""
    __tablename__ = "workflows"
    
    # Identificación
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Información básica
    name = Column(String, nullable=False)
    description = Column(String)
    
    # Integración con n8n
    n8n_workflow_id = Column(String, unique=True, index=True)
    n8n_webhook_url = Column(String)
    
    # Configuración
    nodes = Column(JSON, default=list)  # Nodos del workflow
    connections = Column(JSON, default=dict)  # Conexiones entre nodos
    settings = Column(JSON, default=dict)  # Configuración adicional
    
    # Estado
    is_active = Column(Boolean, default=False)
    last_execution = Column(DateTime)
    execution_count = Column(Integer, default=0)
    success_count = Column(Integer, default=0)
    error_count = Column(Integer, default=0)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    owner = relationship("User", back_populates="workflows")
    
    @property
    def success_rate(self) -> float:
        """Calcular tasa de éxito"""
        if self.execution_count == 0:
            return 0.0
        return round((self.success_count / self.execution_count) * 100, 2)
    
    def __repr__(self):
        return f"<Workflow {self.name} (n8n:{self.n8n_workflow_id})>"
