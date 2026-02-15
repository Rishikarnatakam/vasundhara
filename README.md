# Vasundhara Monorepo

## Project Structure
- `apps/mobile`: React Native / Expo application (Frontend)
- `services/api`: Main Backend API (FastAPI)
- `services/mock-dpi`: Mock DPI Service (FastAPI) for Aadhaar verification simulation

## Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js & npm (Required for Mobile App)

### Backend Services

#### 1. API Service
```bash
cd services/api
python -m venv .venv
# Activate venv:
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```
Check health: http://localhost:8000/health

#### 2. Mock DPI Service
```bash
cd services/mock-dpi
python -m venv .venv
# Activate venv
pip install -r requirements.txt
python main.py
```
Check health: http://localhost:8001/health

### Mobile App (Web Version)
The mobile app is built with React Native (Expo) and configured to run in the browser for easy testing.

1. **Start the App**:
   ```bash
   cd apps/mobile
   npm run web
   ```
   This will launch the interface in your default browser.
   
   *(Note: Android Emulator support is available if you install Android Studio)*
