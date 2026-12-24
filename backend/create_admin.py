"""Create or promote an administrator account. Run: python create_admin.py"""
from getpass import getpass
from sqlalchemy import select
from app.database import Base, engine, SessionLocal
from app.models import User
from app.security import hash_password
Base.metadata.create_all(bind=engine)
name=input('Admin full name: ').strip(); email=input('Admin email: ').strip().lower(); phone=input('Phone: ').strip(); password=getpass('Password (min 8 chars): ')
if not name or not email or len(password)<8: raise SystemExit('Name/email required; password must be at least 8 characters.')
with SessionLocal() as db:
    user=db.scalar(select(User).where(User.email==email))
    if user: user.role='admin'; user.full_name=name; user.phone=phone; user.hashed_password=hash_password(password)
    else: db.add(User(full_name=name,email=email,phone=phone,hashed_password=hash_password(password),role='admin'))
    db.commit()
print('Administrator account created/updated.')
