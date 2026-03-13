from fastapi import APIRouter
from database import notifications_collection

router=APIRouter()

@router.get("/notifications/{email}")
def get_notifications(email:str):

    notes=list(notifications_collection.find({
        "userEmail":email
    }))

    for n in notes:
        n["_id"]=str(n["_id"])

    return notes