from fastapi import FastAPI

app = FastAPI(
    title="ContractLens AI",
    description="AI destekli sözleşme karşılaştırma sistemi",
    version="0.0.1"
)


@app.get("/")
def root():
    return {
        "message": "ContractLens AI backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "ContractLens AI backend is healthy"
    }