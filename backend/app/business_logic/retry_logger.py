
import json
import logging

from datetime import datetime, timezone
from pathlib import Path


class RetryLogger:
    """
    Mencatat proses retry dan fallback ke file JSON.
    """

    def __init__(self, log_file: str = "logs/retry_logs.json"):
        self.log_path = Path(log_file)

        # Membuat folder logs jika belum tersedia.
        self.log_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    def log_attempt(
        self,
        service_name: str,
        attempt: int,
        status: str,
        error: str | None = None,
        fallback_activated: bool = False
    ):
        log_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "service_name": service_name,
            "attempt": attempt,
            "status": status,
            "error": error,
            "fallback_activated": fallback_activated
        }

        try:
            with self.log_path.open("a", encoding="utf-8") as file:
                file.write(
                    json.dumps(log_entry, ensure_ascii=False) + "\n"
                )
        except OSError:
            logging.exception(
                "Gagal menyimpan structured log retry."
            )
