from sqlalchemy import String, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

# This class defines how the "users" table will look inside PostgreSQL
class User(Base):
    __tablename__ = "users"  # Name of the actual table in PostgreSQL

    # ID is the Primary Key. It automatically increments (1, 2, 3...)
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    
    # Name and Email are standard strings. Email must be unique.
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    
    # Storing the password securely (we will use plain text for now to keep it simple)
    password: Mapped[str] = mapped_column(String, nullable=False)
    
    # Boolean flag to see if the user account is active. Defaults to True.
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)