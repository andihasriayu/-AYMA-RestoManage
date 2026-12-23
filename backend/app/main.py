
from fastapi import FastAPI, Depends, HTTPException
from fastapi.exceptions import RequestValidationError
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db

# Import seluruh router
from app.presentation.category_router import router as category_router
from app.presentation.menu_router import router as menu_router
from app.presentation.ingredient_router import router as ingredient_router
from app.presentation.inventory_movement_router import router as inventory_movement_router
from app.presentation.order_router import router as order_router
from app.presentation.transaction_router import router as transaction_router
from app.presentation.audit_log_router import router as audit_log_router
from app.presentation.ai_evaluator_router import router as ai_evaluator_router

# Import Audit Log Middleware
from app.presentation.audit_log_middleware import AuditLogMiddleware

# Import Custom Exceptions
from app.exceptions.business_exceptions import (
    BusinessRuleError,
    ResourceNotFoundError
)

# Import Error Handlers
from app.presentation.error_handlers import (
    resource_not_found_handler,
    business_rule_exception_handler,
    validation_exception_handler,
    system_exception_handler
)


# Inisialisasi aplikasi FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    description="Sistem Manajemen Restoran AYMA RestoManage",
    version="1.0.0"
)


# Registrasi Audit Log Middleware
app.add_middleware(AuditLogMiddleware)


# Registrasi Custom Error Handlers
app.add_exception_handler(
    ResourceNotFoundError,
    resource_not_found_handler
)

app.add_exception_handler(
    BusinessRuleError,
    business_rule_exception_handler
)


# Registrasi Validation Error Handler
app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)


# Registrasi System Error Handler
app.add_exception_handler(
    Exception,
    system_exception_handler
)


# Registrasi seluruh router
app.include_router(category_router)
app.include_router(menu_router)
app.include_router(ingredient_router)
app.include_router(inventory_movement_router)
app.include_router(order_router)
app.include_router(transaction_router)
app.include_router(audit_log_router)
app.include_router(ai_evaluator_router)


# Endpoint halaman utama
@app.get("/")
def home():
    return {
        "message": "Selamat datang di AYMA RestoManage API",
        "application": settings.APP_NAME,
        "version": "1.0.0"
    }


# Endpoint pemeriksaan kesehatan aplikasi dan database
@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "application": settings.APP_NAME,
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database tidak dapat diakses."
        )
