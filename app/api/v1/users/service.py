from app.api.v1.users.repository import UserRepository

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    async def get_user(self, user_id: int):
        return await self.repo.fetch(user_id)