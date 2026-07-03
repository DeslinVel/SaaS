from app.auth.repository import UserRepository
from app.core.security import verify_password, create_access_token

class AuthService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def login(self, email: str, password: str) -> str | None:
        user = await self.repo.get_by_email(email)
        if not user or not user.is_active:
            return None
        if not verify_password(password, user.password_hash):
            return None
        # Create JWT with tenant_id
        token = create_access_token(
            data={"sub": user.email, "tenant_id": str(user.tenant_id)}
        )
        return token