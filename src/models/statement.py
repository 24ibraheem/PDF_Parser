from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class StatementData(BaseModel):
    provider_name: str = Field(..., description="Name of the credit card issuer")
    statement_date: Optional[date] = Field(None, description="Date the statement was issued")
    payment_due_date: Optional[date] = Field(None, description="Date payment is due")
    total_balance: Optional[float] = Field(None, description="Total balance due")
    account_last_4: Optional[str] = Field(None, description="Last 4 digits of the account number")
