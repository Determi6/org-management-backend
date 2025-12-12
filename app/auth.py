from datetime import datetime, timedelta
from jose import jwt, JWTError
import os
from passlib.context import CryptContext
from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
SECRET = os.getenv('JWT_SECRET','dev_secret')
ALGO = os.getenv('JWT_ALGORITHM','HS256')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='admin/login')

def hash_password(p): return pwd_context.hash(p)
def verify_password(p,h): return pwd_context.verify(p,h)

def create_access_token(data:dict, expires_delta: timedelta=None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=60))
    to_encode.update({'exp':expire})
    return jwt.encode(to_encode, SECRET, algorithm=ALGO)

def decode_token(token:str):
    try:
        return jwt.decode(token, SECRET, algorithms=[ALGO])
    except JWTError:
        raise HTTPException(401,"Invalid token")

def get_current_admin_required(token:str = Depends(oauth2_scheme)):
    return decode_token(token)
