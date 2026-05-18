import re
from enum import Enum
from pydantic import BaseModel, EmailStr, Field, field_validator
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Text,
    Enum as SQLEnum,
)
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# --- Pydantic Models for Validation (Step 1) ---


class SKUEnum(str, Enum):
    KAVACH_SHIELD_OM = "KAVACH_SHIELD_OM"
    KALI_YUGA_LINGAM = "KALI_YUGA_LINGAM"
    VASTU_DOSH_PYRAMID = "VASTU_DOSH_PYRAMID"
    RUDRA_SHILA_MALA = "RUDRA_SHILA_MALA"
    AMRIT_JAL_SET = "AMRIT_JAL_SET"
    TRISHUL_SHIELD = "TRISHUL_SHIELD"
    SHILA_PENDANT = "SHILA_PENDANT"


WHOLESALE_PRICES = {
    SKUEnum.KAVACH_SHIELD_OM: 800.0,
    SKUEnum.KALI_YUGA_LINGAM: 1700.0,
    SKUEnum.VASTU_DOSH_PYRAMID: 1100.0,
    SKUEnum.RUDRA_SHILA_MALA: 900.0,
    SKUEnum.AMRIT_JAL_SET: 950.0,
    SKUEnum.TRISHUL_SHIELD: 800.0,
    SKUEnum.SHILA_PENDANT: 700.0,
}


class LeadPayload(BaseModel):
    customer_name: str = Field(..., min_length=1)
    company: str = Field(..., min_length=1)
    email: EmailStr
    phone: str = Field(..., min_length=10)
    sku: SKUEnum
    quantity: int = Field(..., gt=0)
    inquiry_notes: str = Field(default="")

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v):
        # Enforce international E.164 phone number format (e.g. +919876543210)
        pattern = r"^\+?[1-9]\d{1,14}$"
        if not re.match(pattern, v):
            raise ValueError("Phone number must be in E.164 international format")
        return v


# --- SQLAlchemy Models for CRM & Error Log (Step 4 & Edge Cases) ---

Base = declarative_base()


class LeadCRM(Base):
    __tablename__ = "crm_leads"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, index=True)
    company = Column(String, index=True)
    email = Column(String, index=True)
    phone = Column(String)
    sku = Column(SQLEnum(SKUEnum))
    quantity = Column(Integer)
    inquiry_notes = Column(Text)

    # Enrichment Fields
    total_value = Column(Float)
    ai_intent = Column(String)  # HOT, WARM, COLD
    ai_persona = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)


class DeadLetterQueue(Base):
    __tablename__ = "dead_letter_queue"

    id = Column(Integer, primary_key=True, index=True)
    raw_payload = Column(Text)
    error_reason = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


# Database Setup
engine = create_engine(
    "sqlite:///./adishila_crm.db", connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    Base.metadata.create_all(bind=engine)
