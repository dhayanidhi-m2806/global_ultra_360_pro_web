from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from .config import settings
from .database import Base, engine, get_db
from .models import User, EmergencyContact, Incident
from .schemas import RegisterIn, LoginIn, TokenOut, UserOut, ContactIn, ContactOut, SosIn, IncidentOut, IncidentUpdate
from .security import hash_password, verify_password, create_access_token, get_current_user, require_admin

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="1.0.0", description="Global Ultra 360 Pro SOS and incident management API")
origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins or ["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"status": "ok", "service": "Global Ultra 360 Pro API"}

@app.post("/api/auth/register", response_model=UserOut, status_code=201)
def register(data: RegisterIn, db: Session = Depends(get_db)):
    email = data.email.lower()
    if db.scalar(select(User).where(User.email == email)):
        raise HTTPException(409, "An account with this email already exists")
    user = User(full_name=data.full_name.strip(), email=email, phone=data.phone.strip(), hashed_password=hash_password(data.password))
    db.add(user); db.commit(); db.refresh(user)
    return user

@app.post("/api/auth/login", response_model=TokenOut)
def login(data: LoginIn, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == data.email.lower()))
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return TokenOut(access_token=create_access_token(user.id))

@app.get("/api/auth/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user

@app.get("/api/contacts", response_model=list[ContactOut])
def list_contacts(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.scalars(select(EmergencyContact).where(EmergencyContact.owner_id == user.id).order_by(EmergencyContact.id.desc())).all()

@app.post("/api/contacts", response_model=ContactOut, status_code=201)
def add_contact(data: ContactIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    contact = EmergencyContact(owner_id=user.id, name=data.name.strip(), phone=data.phone.strip(), relationship_label=data.relationship_label)
    db.add(contact); db.commit(); db.refresh(contact)
    return contact

@app.delete("/api/contacts/{contact_id}", status_code=204)
def delete_contact(contact_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    contact = db.scalar(select(EmergencyContact).where(EmergencyContact.id == contact_id, EmergencyContact.owner_id == user.id))
    if not contact: raise HTTPException(404, "Contact not found")
    db.delete(contact); db.commit()

@app.post("/api/incidents/sos", response_model=IncidentOut, status_code=201)
def create_sos(data: SosIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    incident = Incident(user_id=user.id, latitude=data.latitude, longitude=data.longitude, accuracy_m=data.accuracy_m, category=data.category, message=data.message)
    db.add(incident); db.commit(); db.refresh(incident)
    return IncidentOut(**incident.__dict__, user_name=user.full_name, user_phone=user.phone)

@app.get("/api/incidents/mine", response_model=list[IncidentOut])
def my_incidents(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(Incident).where(Incident.user_id == user.id).order_by(Incident.created_at.desc())).all()
    return [IncidentOut(**r.__dict__, user_name=user.full_name, user_phone=user.phone) for r in rows]

@app.get("/api/admin/incidents", response_model=list[IncidentOut])
def admin_incidents(_: User = Depends(require_admin), db: Session = Depends(get_db)):
    rows = db.scalars(select(Incident).options(joinedload(Incident.user)).order_by(Incident.created_at.desc())).all()
    return [IncidentOut(**r.__dict__, user_name=r.user.full_name, user_phone=r.user.phone) for r in rows]

@app.patch("/api/admin/incidents/{incident_id}", response_model=IncidentOut)
def update_incident(incident_id: int, data: IncidentUpdate, _: User = Depends(require_admin), db: Session = Depends(get_db)):
    incident = db.scalar(select(Incident).options(joinedload(Incident.user)).where(Incident.id == incident_id))
    if not incident: raise HTTPException(404, "Incident not found")
    incident.status = data.status; incident.admin_note = data.admin_note
    db.commit(); db.refresh(incident)
    return IncidentOut(**incident.__dict__, user_name=incident.user.full_name, user_phone=incident.user.phone)
