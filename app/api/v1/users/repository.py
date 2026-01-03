from sqlalchemy import text
from app.infra.db import AsyncSession

class UserRepository:
    async def fetch(self, user_id: int):
        async with AsyncSession() as session:
            res = await session.execute(
                text("SELECT id, name FROM users WHERE id=:id"),
                {"id": user_id}
            )
            row = res.fetchone()
            return dict(row) if row else None