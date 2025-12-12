from fastapi import APIRouter, HTTPException, Depends
from ..models import OrgCreate
from ..services.org_service_class import OrgService
from ..auth import get_current_admin_required

router = APIRouter(prefix="/org", tags=["org"])
svc = OrgService()

@router.post("/create")
def create(payload:OrgCreate):
    try:
        return svc.create(payload.organization_name,payload.email,payload.password)
    except ValueError as e:
        raise HTTPException(400,str(e))

@router.get("/get")
def get(name:str):
    r=svc.get_by_name(name)
    if not r: raise HTTPException(404,"Not found")
    return r

@router.put("/update")
def update(name:str,new_name:str=None,email:str=None,password:str=None,admin=Depends(get_current_admin_required)):
    try:
        return svc.update(name,new_name,email,password)
    except ValueError as e:
        raise HTTPException(404,str(e))

@router.delete("/delete")
def delete(name:str,admin=Depends(get_current_admin_required)):
    try:
        svc.delete(name)
        return {"message":"deleted"}
    except ValueError as e:
        raise HTTPException(404,str(e))
