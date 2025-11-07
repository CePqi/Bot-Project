from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from app.bot.keyboards import get_start_keyb
from app.core.dao import UserDao
from app.core.shemas import UserRegisterForm, GetUserByIdForm

router = Router()


@router.message(CommandStart)
async def start_router(message: Message, session_with_commit):
    text = (
        "Добро пожаловать в наш ресторан\n"
        "Используйте клавиатуру ниже, чтобы зарезервировать столик"
    )

    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    username = message.from_user.username
    id_client = message.from_user.id

    if not await UserDao.find_one_or_none(
        session_with_commit, GetUserByIdForm(id=id_client)
    ):
        await UserDao.create_field_by_filters(
            session_with_commit,
            UserRegisterForm(
                id=id_client,
                first_name=first_name,
                last_name=last_name,
                username=username,
            ),
        )
    await message.answer(text, reply_markup=get_start_keyb(id_client))
