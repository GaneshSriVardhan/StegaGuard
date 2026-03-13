from pydantic import BaseModel

class DecodeRequest(BaseModel):

 imageUrl:str
 ciphertext:str
 idx:list
 delta:list
 bits:list
 secretKey:str