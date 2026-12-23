
import time

from app.interfaces.review_service_interface import IReviewService
from app.schemas.review_evaluation_schema import GradingSummary
from app.business_logic.fallback_review_service import FallbackReviewService
from app.business_logic.retry_logger import RetryLogger


class RetryReviewService:
    """
    Menangani retry dengan exponential backoff,
    structured logging, dan fallback service.
    """

    def __init__(
        self,
        primary_service: IReviewService,
        fallback_service: IReviewService | None = None,
        max_retries: int = 3,
        base_delay: float = 1.0,
        retry_logger: RetryLogger | None = None
    ):
        if max_retries < 0:
            raise ValueError("Jumlah retry tidak boleh negatif.")

        if base_delay < 0:
            raise ValueError("Jeda retry tidak boleh negatif.")

        self.primary_service = primary_service
        self.fallback_service = (
            fallback_service or FallbackReviewService()
        )
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.retry_logger = retry_logger or RetryLogger()

    def evaluate(self, review: str) -> GradingSummary:
        for attempt in range(self.max_retries + 1):
            try:
                result = self.primary_service.evaluate(review)

                self.retry_logger.log_attempt(
                    service_name="PrimaryReviewService",
                    attempt=attempt + 1,
                    status="success",
                    fallback_activated=False
                )

                return result

            except (ConnectionError, TimeoutError) as error:
                self.retry_logger.log_attempt(
                    service_name="PrimaryReviewService",
                    attempt=attempt + 1,
                    status="retrying" if attempt < self.max_retries else "failed",
                    error=str(error),
                    fallback_activated=False
                )

                if attempt < self.max_retries:
                    delay = self.base_delay * (2 ** attempt)
                    time.sleep(delay)

        # Semua percobaan layanan utama telah gagal.
        try:
            result = self.fallback_service.evaluate(review)

            result.notes = f"[FALLBACK] {result.notes}"

            self.retry_logger.log_attempt(
                service_name="FallbackReviewService",
                attempt=1,
                status="success",
                fallback_activated=True
            )

            return result

        except Exception as error:
            self.retry_logger.log_attempt(
                service_name="FallbackReviewService",
                attempt=1,
                status="failed",
                error=str(error),
                fallback_activated=True
            )
            raise
