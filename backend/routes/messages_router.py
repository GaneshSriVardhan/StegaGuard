from fastapi import APIRouter
from database import messages_collection

router = APIRouter()


@router.get("/messages/{email}")
def get_messages(email:str):

 msgs = list(messages_collection.find(
  {"receiverEmail":email}
 ))

 for m in msgs:
  m["_id"] = str(m["_id"])

 return msgs