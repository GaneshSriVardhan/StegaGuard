from pydantic import BaseModel

class UserCreate(BaseModel):
    clerkId: str
    firstName: str | None = None
    lastName: str | None = None
    email: str