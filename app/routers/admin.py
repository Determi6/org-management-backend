from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..db import master_db, client
from ..auth import verify_password, create_access_token

router = APIRouter(prefix="/admin", tags=["admin"])

class Login(BaseModel):
    email:str
    password:str

@router.post("/login")
def login(data:Login):
    meta=master_db.organizations.find_one({"admin_email":data.email,"deleted_at":{"$exists":False}})
    if not meta: raise HTTPException(401,"Invalid")
    coll=client["orglications_db"][meta["collection_name"]]
    admin=coll.find_one({"email":data.email})
    if not admin or not verify_password(data.password,admin["password"]):
        raise HTTPException(401,"Invalid")
    token=create_access_token({"admin":data.email,"org":meta["organization_name"]})
    return {"access_token":token}
