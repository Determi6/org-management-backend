from ..db import master_db
from datetime import datetime

class AuditService:
    def __init__(self):
        self.coll = master_db.audit_logs

    def log(self, org, action, actor="system", meta=None):
        self.coll.insert_one({
            "organization_name":org,
            "action":action,
            "actor":actor,
            "meta":meta or {},
            "timestamp":datetime.utcnow()
        })
