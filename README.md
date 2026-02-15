# Vasundhara Monorepo

A comprehensive agricultural platform for soil testing, fertilizer recommendations, and farmer advisory services. Vasundhara leverages STCR (Soil Test Crop Response) methodology and AI-powered agronomic advice to help farmers optimize crop yields.

## Project Structure

| Directory | Description |
|-----------|--------------|
| `apps/mobile` | React Native / Expo application — cross-platform mobile frontend for farmers |
| `services/api` | Main Backend API (FastAPI) — soil analysis, fertilizer calculations, AI advice |
| `services/mock-dpi` | Mock DPI Service (FastAPI) — simulates Aadhaar verification for development |

## Key Features

- **Soil Test Analysis**: Enter N, P, K values and get fertilizer recommendations based on TNAU STCR equations
- **Fertilizer Recommendations**: Converts raw nutrient doses to practical bag quantities (Urea, DAP, MOP)
- **AI-Powered Advice**: Integrates with LLM for contextual agronomic guidance
- **Aadhaar Integration**: Mock DPI service for testing farmer identity verification flows

## Setup Instructions

### Prerequisites

- **Python 3.10+** — Required for all backend services
- **Node.js & npm** — Required for the mobile app
- **Virtual environment** — Recommended for isolating Python dependencies

### Backend Services

#### 1. API Service (Port 8000)

The main API handles soil test submissions, runs the STCR calculation engine, and generates AI advice.

```bash
cd services/api
python -m venv .venv

# Activate virtual environment:
# Windows:  .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

**Health check**: http://localhost:8000/health

**Key endpoint**: `POST /analyze/manual` — Submit soil test data (crop, soil_type, N, P, K) to get fertilizer recommendations and AI advice.

#### 2. Mock DPI Service (Port 8001)

Simulates the DigiLocker/Digital Public Infrastructure for Aadhaar-based verification during development.

```bash
cd services/mock-dpi
python -m venv .venv
# Activate venv (same as above)
pip install -r requirements.txt
python main.py
```

**Health check**: http://localhost:8001/health

### Mobile App (Web Version)

The mobile app is built with React Native (Expo) and can run in the browser for quick testing without an emulator.

1. **Start the App**:
   ```bash
   cd apps/mobile
   npm run web
   ```
   This launches the interface in your default browser.

2. **Android Emulator** (optional): Install Android Studio and configure an emulator for native Android testing.

## Running the Full Stack

For end-to-end testing, start services in this order:

1. Start **API Service** (`services/api`) on port 8000
2. Start **Mock DPI Service** (`services/mock-dpi`) on port 8001
3. Start **Mobile App** (`apps/mobile`) with `npm run web`

Ensure the mobile app is configured to point to `http://localhost:8000` for API requests.
