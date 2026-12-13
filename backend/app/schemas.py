from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class SubscriberCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=160)
    phone: str | None = Field(default=None, max_length=40)
    address: str = Field(min_length=3, max_length=240)
    plan_name: str = Field(min_length=2, max_length=100)
    monthly_price: int = Field(default=0, ge=0, description="Precio mensual en céntimos de PEN")
    service_status: str = Field(default="pending", pattern="^(pending|active|suspended)$")
    notes: str | None = Field(default=None, max_length=500)

class SubscriberUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=160)
    phone: str | None = Field(default=None, max_length=40)
    address: str | None = Field(default=None, min_length=3, max_length=240)
    plan_name: str | None = Field(default=None, min_length=2, max_length=100)
    monthly_price: int | None = Field(default=None, ge=0)
    service_status: str | None = Field(default=None, pattern="^(pending|active|suspended)$")
    notes: str | None = Field(default=None, max_length=500)

class SubscriberRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    full_name: str
    phone: str | None
    address: str
    plan_name: str
    monthly_price: int
    service_status: str
    notes: str | None
    is_active: bool
    created_at: datetime
