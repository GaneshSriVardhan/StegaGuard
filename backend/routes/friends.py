from fastapi import APIRouter
from database import friends_collection, notifications_collection
from models.friend_model import FriendRequest

router = APIRouter()

# Send request
@router.post("/send-request")
def send_request(data: FriendRequest):

    existing = friends_collection.find_one({
        "$or":[
            {"senderEmail":data.senderEmail,"receiverEmail":data.receiverEmail},
            {"senderEmail":data.receiverEmail,"receiverEmail":data.senderEmail}
        ]
    })

    if existing:
        return {"message":"Request already exists"}

    friends_collection.insert_one({
        "senderEmail":data.senderEmail,
        "receiverEmail":data.receiverEmail,
        "status":"pending"
    })

    notifications_collection.insert_one({
        "userEmail":data.receiverEmail,
        "type":"friend_request",
        "from":data.senderEmail
    })

    return {"message":"Request sent"}


# Incoming requests
@router.get("/requests/{email}")
def get_requests(email:str):

    reqs=list(friends_collection.find({
        "$or":[
            {"receiverEmail":email},
            {"senderEmail":email}
        ],
        "status":"pending"
    }))

    for r in reqs:
        r["_id"]=str(r["_id"])

    return reqs


# Accept request
@router.post("/accept")
def accept(data:FriendRequest):

    friends_collection.update_one(
        {
            "senderEmail":data.senderEmail,
            "receiverEmail":data.receiverEmail
        },
        {"$set":{"status":"accepted"}}
    )

    notifications_collection.insert_one({
        "userEmail":data.senderEmail,
        "type":"request_accepted",
        "from":data.receiverEmail
    })

    return {"message":"Accepted"}


# Reject request
@router.post("/reject")
def reject(data:FriendRequest):

    friends_collection.delete_one({
        "senderEmail":data.senderEmail,
        "receiverEmail":data.receiverEmail,
        "status":"pending"
    })

    return {"message":"Rejected"}


# Friends list
@router.get("/friends/{email}")
def get_friends(email:str):

    friends=list(friends_collection.find({
        "$or":[
            {"senderEmail":email},
            {"receiverEmail":email}
        ],
        "status":"accepted"
    }))

    for f in friends:
        f["_id"]=str(f["_id"])

    return friends


# Remove friend
@router.post("/remove")
def remove(data:FriendRequest):

    friends_collection.delete_one({
        "$or":[
            {"senderEmail":data.senderEmail,"receiverEmail":data.receiverEmail},
            {"senderEmail":data.receiverEmail,"receiverEmail":data.senderEmail}
        ],
        "status":"accepted"
    })

    return {"message":"Removed"}