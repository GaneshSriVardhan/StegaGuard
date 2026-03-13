from fastapi import APIRouter
from database import users_collection
from kyber_utils import generate_kyber_keys
from models.user_model import UserCreate
from dilithium_utils import generate_dilithium_keys
router = APIRouter()

@router.get("/users")
def get_users():
    users = list(users_collection.find({}, {"_id":0, "email":1}))
    return users


@router.post("/create-user")
def create_user(user: UserCreate):

    existing = users_collection.find_one({"clerkId": user.clerkId})

    if existing:
        return {"message": "User already exists"}

    keys = generate_kyber_keys(user.clerkId)
    dilithium_keys = generate_dilithium_keys(user.clerkId)
    new_user = {
        "clerkId": user.clerkId,
        "firstName": user.firstName,
        "lastName": user.lastName,
        "email": user.email,
        "kyberPublicKey": keys["public_key"],
        "dilithiumPublicKey": dilithium_keys["public_key"]
    }

    users_collection.insert_one(new_user)

    return {
        "message": "User created",
        "kyberPrivateKey": keys["private_key"],
        "dilithiumPrivateKey": dilithium_keys["private_key"]
    }


@router.get("/public-key/{clerkId}")
def get_public_key(clerkId: str):

    user = users_collection.find_one({"clerkId": clerkId})

    if not user:
        return {"error": "User not found"}

    return {
        "clerkId": clerkId,
        "kyberPublicKey": user["kyberPublicKey"],
        "dilithiumPublicKey": user["dilithiumPublicKey"]
    }

@router.get("/public-key-by-email/{email}")
def get_public_key_by_email(email: str):

    user = users_collection.find_one({"email": email})

    if not user:
        return {"error": "User not found"}

    return {
        "email": email,
        "kyberPublicKey": user["kyberPublicKey"],
        "dilithiumPublicKey": user["dilithiumPublicKey"]
    }