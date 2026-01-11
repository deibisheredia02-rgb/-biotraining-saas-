"""
Modelo de Campaña de Marketing
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON, Enum, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base
import enum


class CampaignType(str, enum.Enum):
    """Tipos de campaña"""
    EMAIL = "email"
    SOCIAL = "social"
    NURTURING = "nurturing"
    MIXED = "mixed"


class CampaignStatus(str, enum.Enum):
    """Estados de campaña"""
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"


class Campaign(Base):
    """Modelo de Campaña de Marketing"""
    __tablename__ = "campaigns"
    
    # Identificación
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Información básica
    name = Column(String, nullable=False)
    description = Column(String)
    campaign_type = Column(Enum(CampaignType), nullable=False)
    status = Column(Enum(CampaignStatus), default=CampaignStatus.DRAFT)
    
    # Configuración (JSON flexible para diferentes tipos)
    config = Column(JSON, default=dict)
    target_audience = Column(JSON, default=dict)
    
    # Métricas
    emails_sent = Column(Integer, default=0)
    emails_opened = Column(Integer, default=0)
    emails_clicked = Column(Integer, default=0)
    emails_bounced = Column(Integer, default=0)
    conversions = Column(Integer, default=0)
    revenue = Column(Float, default=0.0)
    
    # Fechas
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    owner = relationship("User", back_populates="campaigns")
    
    @property
    def open_rate(self) -> float:
        """Calcular tasa de apertura"""
        if self.emails_sent == 0:
            return 0.0
        return round((self.emails_opened / self.emails_sent) * 100, 2)
    
    @property
    def click_rate(self) -> float:
        """Calcular tasa de clics"""
        if self.emails_sent == 0:
            return 0.0
        return round((self.emails_clicked / self.emails_sent) * 100, 2)
    
    @property
    def bounce_rate(self) -> float:
        """Calcular tasa de rebote"""
        if self.emails_sent == 0:
            return 0.0
        return round((self.emails_bounced / self.emails_sent) * 100, 2)
    
    @property
    def conversion_rate(self) -> float:
        """Calcular tasa de conversión"""
        if self.emails_sent == 0:
            return 0.0
        return round((self.conversions / self.emails_sent) * 100, 2)
    
    @property
    def roi(self) -> float:
        """Calcular ROI simplificado"""
        cost = self.emails_sent * 0.01  # $0.01 por email
        if cost == 0:
            return 0.0
        return round((self.revenue / cost) - 1, 2) * 100
    
    def __repr__(self):
        return f"<Campaign {self.name} ({self.status.value})>"
