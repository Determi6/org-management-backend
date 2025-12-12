from pymongo import ReturnDocument
from ..db import master_db, client
from ..auth import hash_password
from datetime import datetime
from ..services.audit_service import AuditService

class OrgService:
    def __init__(self):
        self.master = master_db
        self.orgdb = client["orglications_db"]
        self.audit = AuditService()

    def _c(self,name): return f"org_{name.lower()}"

    def create(self,name,email,pwd):
        if self.master.organizations.find_one({"organization_name":name}):
            raise ValueError("Organization already exists")
        coll = self.orgdb[self._c(name)]
        coll.insert_one({"email":email,"password":hash_password(pwd),"role":"admin","created_at":datetime.utcnow()})
        meta={"organization_name":name,"collection_name":self._c(name),"admin_email":email,"created_at":datetime.utcnow()}
        self.master.organizations.insert_one(meta)
        self.audit.log(name,"create_organization",actor=email)
        return meta

    def get_by_name(self,name):
        return self.master.organizations.find_one({"organization_name":name,"deleted_at":{"$exists":False}})

    def update(self,name,new_name=None,email=None,password=None):
        m=self.get_by_name(name)
        if not m: raise ValueError("Not found")
        updates={}
        if new_name: updates["organization_name"]=new_name
        if email: updates["admin_email"]=email

        if updates:
            self.master.organizations.update_one({"organization_name":name},{"$set":updates})

        if password:
            coll=self.orgdb[m["collection_name"]]
            coll.update_one({"email":m["admin_email"]},{"$set":{"password":hash_password(password)}})

        self.audit.log(new_name or name,"update_org_meta",actor=email or m["admin_email"])
        return self.get_by_name(new_name or name)

    def delete(self,name):
        m=self.get_by_name(name)
        if not m: raise ValueError("Not found")
        self.master.organizations.update_one({"organization_name":name},{"$set":{"deleted_at":datetime.utcnow()}})
        self.audit.log(name,"soft_delete_organization",actor=m["admin_email"])
        return True
