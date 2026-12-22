
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

from app.database import SessionLocal
from app.business_logic.audit_log_service import record_activity


class AuditLogMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        # Mengambil alamat IP pengguna
        ip_address = (
            request.client.host
            if request.client
            else "unknown"
        )

        # Mengambil endpoint dan HTTP method
        endpoint = request.url.path
        method = request.method

        try:
            response = await call_next(request)
            status_code = response.status_code

        except Exception:
            status_code = 500
            raise

        finally:
            # Menyimpan aktivitas ke database
            db = SessionLocal()

            try:
                record_activity(
                    db=db,
                    ip_address=ip_address,
                    endpoint=endpoint,
                    method=method,
                    status_code=status_code
                )
            except Exception as error:
                print(f"Gagal menyimpan audit log: {error}")
            finally:
                db.close()

        return response
