# Create a base model BaseNotification(BaseModel) with:
# • notification_id: UUID (auto-generated)
from pydantic import BaseModel, ValidationError, Field
from uuid import UUID, uuid4
from datetime import datetime, UTC
from typing import Literal
# • created_at: datetime (auto-generated UTC)
# • is_read: bool = False
class BaseNotification(BaseModel):
    notification_id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory = lambda: datetime.now(UTC))
    is_read: bool = False
# Create two child models inheriting from it:
# • EmailNotification: adds recipient_email: str and subject: str
# • SMSNotification: adds phone_number: str and carrier: Literal["Jio", "Airtel", "Vi"]
class EmailNotification(BaseNotification):
    recipient_email: str
    subject: str
class SMSNotification(BaseNotification):
    phone_number: str
    carrier: Literal["Jio","Airtel", "Vi"]
# Instantiate both and confirm they automatically get notification_id and created_at.

try:
    e1 = EmailNotification(
        recipient_email= "mehtadhruv208@gmail.com",
        subject = "Test Subject"
    )
    s1 = SMSNotification(
        phone_number= "+91-8287411016",
        carrier="Jio"
    )
    print(e1.model_dump_json(indent=2))
    print("-"*50)
    print(s1.model_dump_json(indent=2))
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")