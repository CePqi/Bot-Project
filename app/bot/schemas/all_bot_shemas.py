from pydantic import BaseModel
from datetime import date


class UserRegisterForm(BaseModel):
    id: int
    first_name: str
    last_name: str | None
    username: str


class GetUserByIdForm(BaseModel):
    id: int


class GetTablesBySeatsAndTime(BaseModel):
    start_time: int
    end_time: int
    max_seats: int


class BusyTableRegisterForm(BaseModel):
    user_id: int
    table_id: int
    data: date


class DeleteFieldBusyTableForm(BaseModel):
    user_id: int
    table_id: int
    data: date
