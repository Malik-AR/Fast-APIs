from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import SessionLocal
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse

router = APIRouter()

# Dependency function: Opens a database session when an API request comes in,
# and automatically closes it when the request is finished.
async def get_db():
    async with SessionLocal() as session:
        yield session


# The API Endpoint to create a user
# It receives data matching 'UserCreate' and returns a response matching 'UserResponse'
@router.post("/", response_model=UserResponse)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    
    # 1. Check if a user with this email already exists in the database
    query = select(User).where(User.email == user_data.email)
    result = await db.execute(query)
    existing_user = result.scalar_one_or_none()
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # 2. Convert incoming Pydantic data into our SQLAlchemy Database Model format
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        password=user_data.password  # In production, you would hash this first!
    )

    # 3. Add to the database session and commit the transaction
    db.add(new_user)
    await db.commit()
    
    # 4. Refresh our Python object to fetch the newly generated ID from PostgreSQL
    await db.refresh(new_user)

    # 5. Return the database object. FastAPI automatically converts it to match 'UserResponse'
    return new_user