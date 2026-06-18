from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.user import User
from app.schemas.user import UserCreate

async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(User).filter(User.email == email))
    return result.scalars().first()

async def create_user(db: AsyncSession, user_in: UserCreate):
    # Simulate password hashing for now
    fake_hashed_password = user_in.password + "notsecurehash"
    
    db_user = User(
        name=user_in.name,
        email=user_in.email,
        hashed_password=fake_hashed_password
    )
    
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)  # Gives us the generated ID back from PostgreSQL
    return db_user