# Global Ultra 360 Pro — Web Application

A responsive browser-based SOS and incident-management application. The Flutter/mobile client has been removed from this edition.

## Stack
- Frontend: React + TypeScript + Vite, Leaflet/OpenStreetMap
- Backend: FastAPI + SQLAlchemy
- Database: SQLite by default for local setup; PostgreSQL supported through `DATABASE_URL`
- Authentication: signed bearer tokens and PBKDF2 password hashing

## Features
- Responsive public sign-in/registration experience
- User dashboard and account-specific incident history
- One-tap SOS incident creation with browser GPS permission
- Trusted emergency contact CRUD and click-to-call
- Current location map with OpenStreetMap
- Admin incident queue and status updates
- API documentation at `/docs`

## Run on Windows
### 1. Backend
```powershell
cd backend
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```
API: http://127.0.0.1:8000  | Swagger: http://127.0.0.1:8000/docs

### 2. Create administrator
Open another backend terminal:
```powershell
cd backend
.venv\Scripts\activate
python create_admin.py
```
Register normal users through the web page. Sign in to the admin account created above to access Admin Monitor.

### 3. Frontend
```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```
Open http://localhost:5173

## Environment
Frontend `.env`: `VITE_API_URL=http://127.0.0.1:8000`

Backend `.env` supports `DATABASE_URL`, `SECRET_KEY`, `CORS_ORIGINS`. For PostgreSQL, set e.g. `DATABASE_URL=postgresql+psycopg://user:password@localhost:5432/global_ultra`.

## Safety and deployment notes
- SOS creates a record in this application; it does **not** contact police, ambulance, or dispatch operators.
- Browser geolocation requires user permission and a secure context (HTTPS, or localhost during development). Browser tabs cannot guarantee continuous background tracking.
- Emergency-contact SMS, email, and push notifications are not active until a real provider is configured and tested. Do not represent an alert as delivered unless provider delivery is confirmed.
- Use HTTPS, a strong unique `SECRET_KEY`, backups, rate limiting, audit logging, and privacy/legal review before production deployment. This project is a development starter, not a certified emergency dispatch system.


## Android application
See `ANDROID_BUILD_GUIDE.md` for packaging this React app as a native Android APK using Capacitor. The Android project is generated locally with `npx cap add android` after npm dependencies are installed. A public HTTPS backend URL is required for a release APK.
