from aiogram.fsm.state import StatesGroup, State


class FSM(StatesGroup):
    count = State()
    calendar = State()
    time = State()
    choose_table = State()
    final_text = State()
