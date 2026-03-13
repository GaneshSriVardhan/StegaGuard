from pydantic import BaseModel

class FriendRequest(BaseModel):
    senderEmail: str
    receiverEmail: str