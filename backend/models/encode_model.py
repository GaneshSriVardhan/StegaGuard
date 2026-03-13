from pydantic import BaseModel

class EncodeRequest(BaseModel):

    senderEmail:str
    receiverEmail:str
    message:str
    imageUrl:str
    secretKey: str