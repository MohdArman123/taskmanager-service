from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta
from core.security import hash_password, verify_password, create_access_token
from services.user_service import UserService

class AuthService:
    @staticmethod
    async def register_user(db: AsyncSession, username: str, email: str, password: str):
        existing = await UserService.get_user_by_username(db, username)
        if existing:
            return None, "Username already exists"
        
        existing = await UserService.get_user_by_email(db, email)
        if existing:
            return None, "Email already exists"
        
        from schemas.user_schemas import UserCreate
        user_data = UserCreate(username=username, email=email, password=password)
        user = await UserService.create_user(db, user_data)
        return user, None
    
    @staticmethod
    async def authenticate_user(db: AsyncSession, username: str, password: str):
        user = await UserService.get_user_by_username(db, username)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user
    
    @staticmethod
    async def generate_access_token(user_id: int, username: str, role: str) -> str:
        expires = timedelta(minutes=30)
        access_token = create_access_token(
            data={"sub": username, "user_id": user_id, "role": role},
            expires_delta=expires
        )
        return access_token