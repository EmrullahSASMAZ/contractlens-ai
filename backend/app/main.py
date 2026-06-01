from fastapi import FastAPI

from app.core.config import settings
from app.routes import health_routes
from app.routes import contract_routes
from app.routes import text_extraction_routes
from app.routes import clause_routes
from app.routes import comparison_routes
from app.routes import comparison_result_routes
from app.routes import risk_report_routes

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION
)


app.include_router(health_routes.router)
app.include_router(contract_routes.router)
app.include_router(text_extraction_routes.router)
app.include_router(clause_routes.router)
app.include_router(comparison_routes.router)
app.include_router(comparison_result_routes.router)
app.include_router(risk_report_routes.router)


@app.get("/")
def root():
    return {
        "message": "ContractLens AI backend is running",
        "version": settings.APP_VERSION
    }