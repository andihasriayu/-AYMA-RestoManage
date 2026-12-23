
from fastapi import APIRouter
from fastapi.testclient import TestClient

from app.main import app
from app.database import get_db
from app.exceptions.business_exceptions import (
    ResourceNotFoundError,
    InvalidStockError,
    InvalidIngredientError,
    InvalidTransactionError
)


# raise_server_exceptions=False agar respons HTTP 500
# dapat diperiksa tanpa meneruskan exception ke pytest.
client = TestClient(
    app,
    raise_server_exceptions=False
)


# Router khusus untuk simulasi kesalahan sistem
system_error_router = APIRouter()


@system_error_router.get("/test-system-error")
def trigger_system_error():
    raise RuntimeError("Simulasi kesalahan internal.")


app.include_router(system_error_router)


def test_resource_not_found_handler():
    async def override_get_db():
        raise ResourceNotFoundError("Data tidak ditemukan.")
        yield

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/inventory-movements/999999")

        assert response.status_code == 404
        assert response.json() == {
            "success": False,
            "message": "Data tidak ditemukan."
        }
    finally:
        app.dependency_overrides.clear()


def test_invalid_stock_handler():
    async def override_get_db():
        raise InvalidStockError("Stok tidak mencukupi.")
        yield

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/inventory-movements/1")

        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "Stok tidak mencukupi."
        }
    finally:
        app.dependency_overrides.clear()


def test_invalid_ingredient_handler():
    async def override_get_db():
        raise InvalidIngredientError(
            "Nama bahan minimal 3 karakter."
        )
        yield

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/ingredients/1")

        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "Nama bahan minimal 3 karakter."
        }
    finally:
        app.dependency_overrides.clear()


def test_invalid_transaction_handler():
    async def override_get_db():
        raise InvalidTransactionError(
            "Pembayaran tidak valid."
        )
        yield

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/transactions/1")

        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "Pembayaran tidak valid."
        }
    finally:
        app.dependency_overrides.clear()


def test_validation_error_handler():
    response = client.post(
        "/transactions/",
        json={
            "order_id": -1,
            "payment_method": "QRIS"
        }
    )

    assert response.status_code == 422
    assert response.json()["success"] is False
    assert response.json()["message"] == (
        "Data yang dikirim tidak valid."
    )
    assert len(response.json()["errors"]) > 0


def test_system_error_handler():
    response = client.get("/test-system-error")

    assert response.status_code == 500
    assert response.json() == {
        "success": False,
        "message": "Terjadi kesalahan internal pada server."
    }
