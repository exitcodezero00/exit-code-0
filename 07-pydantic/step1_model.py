from pydantic import BaseModel, ValidationError


class Signup(BaseModel):
    name: str
    quantity: int


signup = Signup(name="Ada Lopez", quantity="2")  # a string goes in
print(signup)
print(type(signup.quantity))
print()

try:
    Signup(name=42, quantity=None)
except ValidationError as error:
    print(error)
