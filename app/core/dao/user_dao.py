from app.core.dao.base_dao import BaseDAO
from app.core.models import Users


class UserDao(BaseDAO[Users]):
    model = Users
