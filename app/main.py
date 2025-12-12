from fastapi import FastAPI
from .routers import admin
from .routers import orgs_full as orgs

app = FastAPI(
    title='Org Management Service',
    description='Student-friendly backend with soft delete + audit logging.',
    version='1.0.0'
)

app.include_router(orgs.router)
app.include_router(admin.router)

@app.get('/')
def root():
    return {'message':'Org Management API'}

@app.get('/health')
def health():
    return {'status':'ok'}
