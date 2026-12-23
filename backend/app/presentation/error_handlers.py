import logging

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.exceptions.business_exceptions import (
    BusinessRuleError,
    ResourceNotFoundError
)


logger = logging.getLogger(__name__)


# 404 - Data tidak ditemukan
async def resource_not_found_handler(
    request: Request,
    exc: ResourceNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": str(exc)
        }
    )


# 400 - Kesalahan aturan bisnis
async def business_rule_exception_handler(
    request: Request,
    exc: BusinessRuleError
):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "message": str(exc)
        }
    )


# 422 - Kesalahan validasi input Pydantic
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    errors = [
        {
            "field": ".".join(str(part) for part in error["loc"]),
            "message": error["msg"],
            "type": error["type"]
        }
        for error in exc.errors()
    ]

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Data yang dikirim tidak valid.",
            "errors": errors
        }
    )


# 500 - Kesalahan sistem yang tidak terduga
async def system_exception_handler(
    request: Request,
    exc: Exception
):
    logger.exception(
        "System error pada endpoint %s",
        request.url.path
    )

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Terjadi kesalahan internal pada server."
        }
    )