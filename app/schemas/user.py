from pydantic import BaseModel, EmailStr

# Schema 1: Data required to CREATE a user (Incoming request)
# Notice we don't ask for "id" or "is_active" here because the database handles those automatically.
class UserCreate(BaseModel):
    name: str
    email: EmailStr  # Pydantic automatically validates that this looks like a proper email
    password: str

# Schema 2: Data sent back to the client after creation (Outgoing response)
# We include "id" and "is_active", but we EXCLUDE the password for security.
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool

    # This tells Pydantic to read standard SQLAlchemy models instead of just raw Python dictionaries
    model_config = {"from_attributes": True}