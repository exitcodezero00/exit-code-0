import json

from pydantic import BaseModel, Field, ValidationError

from step2_rules import Order


class Address(BaseModel):
    city: str
    country: str = Field(min_length=2, max_length=2)


class Company(BaseModel):
    name: str
    address: Address


class Signup(Order):  # all the rules of Order, plus these fields
    id: int
    name: str = Field(min_length=2)
    source: str
    company: Company
    talks: list[str]


if __name__ == "__main__":
    with open("signups.jsonl") as f:
        row = json.loads(f.readline())
    signup = Signup.model_validate(row)
    print(repr(signup.company.address))
    print(signup.company.address.city, signup.talks)

    row["company"]["address"]["country"] = "France"
    row["talks"] = ["python", 3]
    try:
        Signup.model_validate(row)
    except ValidationError as error:
        for e in error.errors():
            print(e["loc"], "->", e["msg"])
