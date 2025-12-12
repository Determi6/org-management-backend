Organization Management Backend – FastAPI

This is a backend service built using FastAPI and MongoDB for managing organizations in a simple multi-tenant style.
It includes APIs to create, fetch, update, and delete organizations, along with admin login using JWT authentication.

This project is implemented in a student-friendly but slightly unique way using a class-based service layer, soft delete, and basic audit logging.

-Features

  Create / Get / Update / Delete Organizations

  Soft delete support (organizations are not removed permanently)

  Class-based OrgService for cleaner structure

  Admin login with JWT authentication

  Audit logs for actions such as create, update, and delete

  MongoDB master DB + org DB separation

  Simple modular architecture (routers, services, models, auth)

📁 Project Structure
backend/
│── app/
│   ├── main.py                → FastAPI app entry
│   ├── db.py                  → MongoDB connection
│   ├── models.py              → Pydantic models
│   ├── auth.py                → JWT + password hashing
│   ├── services/
│   │      ├── org_service_class.py   → Class-based org service
│   │      └── audit_service.py       → Basic audit logging
│   ├── routers/
│   │      ├── orgs_full.py           → Org endpoints (CRUD)
│   │      └── admin.py               → Admin login
│── requirements.txt
│── README.md
│── ARCHITECTURE.md
│── .env.example

-How to Run the Project
1. Install Dependencies
pip install -r requirements.txt

2. Create Environment File

Copy the example file:

cp .env.example .env


Update the values:

MONGODB_URI=<your_mongo_connection_string>
JWT_SECRET=<your_secret_key>

3. Start the Server
uvicorn app.main:app --reload --port 8000

-API Endpoints
1️)Create organization

POST /org/create

{
  "organization_name": "Acme",
  "email": "admin@acme.com",
  "password": "Admin123"
}

2️)Get organization

GET /org/get?name=Acme

3️)Update organization

PUT /org/update?name=Acme&new_name=AcmeNew&email=new@acme.com

Requires Authorization: Bearer <token>

4️)Soft delete organization

DELETE /org/delete?name=Acme

Requires Authorization: Bearer <token>

5️)Admin login

POST /admin/login

{
  "email": "admin@acme.com",
  "password": "Admin123"
}


Returns:

{
  "access_token": "jwt_token_here"
}

-Database Overview
  Master DB (master_db)

  Stores metadata:

  organization_name

  admin_email
  
  collection_name

  created_at / updated_at

  deleted_at (for soft delete)

  Organization DB (orglications_db)

  Each org has its own collection:

  org_<organization_name>

  Stores:

  admin user

  hashed password

  role

-Design Choices

  Class-based service (OrgService) makes logic easier to test and maintain.

  Soft delete prevents accidental data loss.

  Audit logs add basic traceability for admin actions.

  JWT authentication protects update/delete routes.

  Pydantic models ensure request validation.

  These are simple but meaningful additions that make the project look clean and well thought out.
