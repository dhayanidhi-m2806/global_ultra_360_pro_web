# Global Ultra 360 Pro — Android Application Build Guide

This package wraps the existing React + TypeScript web client in a native Android shell using Capacitor. The FastAPI backend remains a separately hosted service.

## Requirements on Windows
- Node.js 20 or newer and npm
- Android Studio (current stable) with Android SDK and Build Tools installed
- JDK 17 (recommended for this Capacitor 6 Android project)
- A deployed FastAPI backend reachable over HTTPS for a real-device/release APK

## 1. Configure the backend URL
1. Deploy the `backend` folder to a server with HTTPS, or use a reachable development server.
2. In `frontend`, copy `.env.example` to `.env`.
3. Set `VITE_API_URL` to the backend base URL, for example `https://api.your-domain.com`.
4. Do not use `127.0.0.1` or `localhost` in a phone APK: those addresses refer to the phone itself.

For Android Emulator only, a local backend running on the host computer can usually be reached at `http://10.0.2.2:8000`; configure FastAPI CORS accordingly. For a physical phone, use the computer's LAN IP and ensure both devices are on the same network. HTTP cleartext is not enabled for release builds; prefer HTTPS.

## 2. Install and generate the Android project
Open PowerShell in `frontend`:

```powershell
npm install
npm run build
npx cap add android
npx cap sync android
npx cap open android
```

Android Studio opens the generated native project. Let Gradle sync complete, select an emulator or connect an Android phone with USB debugging enabled, then run the app.

## 3. Build an APK
From Android Studio: **Build → Build Bundle(s) / APK(s) → Build APK(s)**.

Or from PowerShell inside `frontend` after Android project generation:

```powershell
npm run android:sync
cd android
.\gradlew.bat assembleDebug
```

Debug APK output: `frontend/android/app/build/outputs/apk/debug/app-debug.apk`.

For a signed release APK/AAB, create a signing key and configure a release signingConfig in the Android Gradle project. Never share the private keystore or its passwords.

## 4. Updating the Android app after web changes

```powershell
npm run build
npx cap sync android
```

Then rebuild from Android Studio.

## Native capabilities and limitations
- GPS is requested through the Capacitor Geolocation plugin on Android. The user must grant location permission.
- This implementation obtains location when the user requests it or activates SOS; it does not provide continuous background tracking. Background tracking needs a dedicated foreground service, persistent notification, additional permissions, and battery/privacy testing.
- SOS currently records an incident in the FastAPI backend. It does not automatically contact police, ambulance, or dispatch operators. SMS/push delivery needs a configured provider and delivery verification.
- The backend must be online and reachable for sign-in, incident creation, and admin monitoring.
- Test on actual Android devices, including permission denial, GPS disabled, network loss, expired login, and duplicate SOS taps before any real-world use.
