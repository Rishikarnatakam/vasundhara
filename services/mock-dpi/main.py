from fastapi import FastAPI

app = FastAPI(title="Mock DPI Service", version="1.0.0")

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "mock-dpi"}

@app.post("/verify/aadhaar")
async def verify_aadhaar(aadhaar_number: str):
    # Simulate Aadhaar verification
    if len(aadhaar_number) == 12:
        return {"valid": True, "message": "Aadhaar verified successfully"}
    return {"valid": False, "message": "Invalid Aadhaar number"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
