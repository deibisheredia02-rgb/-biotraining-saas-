"""
Modelo de Usuario
"""
from sqlalchemy import Column, Integer, String, DateTime, Enum, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base
import bcrypt
import enum


class SubscriptionTier(str, enum.Enum):
    """Niveles de suscripción"""
    BASICO = "basico"
    PRO = "pro"
    BUSINESS = "business"
    ENTERPRISE = "enterprise"


class SubscriptionStatus(str, enum.Enum):
    """Estados de suscripción"""
    ACTIVE = "active"
    CANCELLED = "cancelled"
    EXPIRED = "expired"
    TRIAL = "trial"


class User(Base):
    """Modelo de Usuario"""
    __tablename__ = "users"
    
    # Identificación
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    
    # Información personal/empresa
    company_name = Column(String, nullable=False)
    full_name = Column(String)
    phone = Column(String)
    
    # Suscripción
    subscription_tier = Column(
        Enum(SubscriptionTier),
        default=SubscriptionTier.BASICO,
        nullable=False
    )
    subscription_status = Column(
        Enum(SubscriptionStatus),
        default=SubscriptionStatus.TRIAL,
        nullable=False
    )
    subscription_start = Column(DateTime, default=datetime.utcnow)
    subscription_end = Column(DateTime)
    
    # Metadata
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime)
    
    # Relaciones
    campaigns = relationship("Campaign", back_populates="owner", cascade="all, delete-orphan")
    workflows = relationship("Workflow", back_populates="owner", cascade="all, delete-orphan")
    
    def set_password(self, password: str):
        """Hash y guardar contraseña"""
        salt = bcrypt.gensalt()
        self.hashed_password = bcrypt.hashpw(
            password.encode('utf-8'),
            salt
        ).decode('utf-8')
    
    def verify_password(self, password: str) -> bool:
        """Verificar contraseña"""
        return bcrypt.checkpw(
            password.encode('utf-8'),
            self.hashed_password.encode('utf-8')
        )
    
    @property
    def is_premium(self) -> bool:
        """Verificar si tiene plan premium"""
        return self.subscription_tier in [
            SubscriptionTier.PRO,
            SubscriptionTier.BUSINESS,
            SubscriptionTier.ENTERPRISE
        ]
    
    @property
    def max_workflows(self) -> int:
        """Máximo de workflows según plan"""
        limits = {
            SubscriptionTier.BASICO: 5,
            SubscriptionTier.PRO: 20,
            SubscriptionTier.BUSINESS: 50,
            SubscriptionTier.ENTERPRISE: 999
        }
        return limits.get(self.subscription_tier, 5)
    
    def __repr__(self):
        return f"<User {self.email} ({self.subscription_tier.value})>"
