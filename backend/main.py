from fastapi import FastAPI

app = FastAPI(
    title="EvidenceAI API",
    description="AI-powered Knowledge & Compliance Platform",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "project": "EvidenceAI",
        "status": "Running 🚀",
        "message": "Welcome to the EvidenceAI API!"
    }