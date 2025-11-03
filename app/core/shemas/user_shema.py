from pydantic import BaseModel


class UserRegisterForm(BaseModel):
    first_name: str
    last_name: str | None
    username: str
