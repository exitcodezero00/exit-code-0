from datetime import date
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, ValidationError
from pydantic import field_validator, model_validator


class Order(BaseModel):
    email: EmailStr
    ticket: Literal["standard", "student", "vip"]
    quantity: int = Field(ge=1, le=5)
    signed_up: date

    @field_validator("signed_up")
    @classmethod
    def during_registration(cls, day):
        if not date(2026, 3, 1) <= day < date(2026, 9, 15):
            raise ValueError("outside the registration period")
        return day

    @model_validator(mode="after")
    def one_student_ticket(self):
        if self.ticket == "student" and self.quantity > 1:
            raise ValueError("only one student ticket per person")
        return self


if __name__ == "__main__":
    bad = {"email": "ada at example.com", "ticket": "gold",
           "quantity": 40, "signed_up": "2026-02-10"}
    student = {"email": "ben@example.com", "ticket": "student",
               "quantity": 3, "signed_up": "2026-04-02"}
    for row in [bad, student]:
        try:
            Order.model_validate(row)
        except ValidationError as error:
            print(error.error_count(), "error(s)")
            for e in error.errors():
                print(" ", *e["loc"], "->", e["msg"])
