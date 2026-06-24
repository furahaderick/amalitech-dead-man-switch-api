from pydantic import BaseModel, Field, EmailStr


class MonitorCreate(BaseModel):
    id: str
    timeout: int = Field(gt=0)
    alert_email: EmailStr


class MonitorResponse(BaseModel):
    id: str
    timeout: int
    alert_email: str
    status: str

    model_config = {"from_attributes": True}
