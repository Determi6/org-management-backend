from pydantic import BaseModel, Field, EmailStr

class OrgCreate(BaseModel):
    organization_name: str = Field(..., min_length=2)
    email: EmailStr
    password: str = Field(..., min_length=6)
