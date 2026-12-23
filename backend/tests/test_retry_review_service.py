
import json

from app.business_logic.retry_review_service import RetryReviewService
from app.business_logic.retry_logger import RetryLogger
from app.interfaces.review_service_interface import IReviewService
from app.schemas.review_evaluation_schema import GradingSummary


class SuccessfulReviewService(IReviewService):
    def evaluate(self, review: str) -> GradingSummary:
        return GradingSummary(
            grade="A",
            similarity_score=0.90,
            notes="Evaluasi layanan utama berhasil."
        )


class TemporaryFailureService(IReviewService):
    def __init__(self):
        self.calls = 0

    def evaluate(self, review: str) -> GradingSummary:
        self.calls += 1

        if self.calls == 1:
            raise ConnectionError("Layanan sementara tidak tersedia.")

        return GradingSummary(
            grade="B",
            similarity_score=0.75,
            notes="Layanan berhasil setelah retry."
        )


class FailedReviewService(IReviewService):
    def __init__(self):
        self.calls = 0

    def evaluate(self, review: str) -> GradingSummary:
        self.calls += 1
        raise ConnectionError("Layanan utama gagal.")


class FakeFallbackService(IReviewService):
    def __init__(self):
        self.calls = 0

    def evaluate(self, review: str) -> GradingSummary:
        self.calls += 1

        return GradingSummary(
            grade="C",
            similarity_score=0.50,
            notes="Evaluasi dari layanan cadangan."
        )


# Pengujian 1: Layanan berhasil pada percobaan pertama
def test_service_success_first_attempt(tmp_path):
    primary = SuccessfulReviewService()
    logger = RetryLogger(str(tmp_path / "retry_logs.json"))

    service = RetryReviewService(
        primary_service=primary,
        retry_logger=logger,
        base_delay=0
    )

    result = service.evaluate("Makanan enak dan pelayanan ramah")

    assert result.grade == "A"
    assert "[FALLBACK]" not in result.notes

    log_data = json.loads(
        (tmp_path / "retry_logs.json").read_text(encoding="utf-8").splitlines()[0]
    )

    assert log_data["status"] == "success"
    assert log_data["attempt"] == 1
    assert log_data["fallback_activated"] is False


# Pengujian 2: Gagal sementara lalu berhasil
def test_service_temporary_failure_then_success(tmp_path, monkeypatch):
    primary = TemporaryFailureService()
    logger = RetryLogger(str(tmp_path / "retry_logs.json"))

    delays = []
    monkeypatch.setattr(
        "app.business_logic.retry_review_service.time.sleep",
        lambda delay: delays.append(delay)
    )

    service = RetryReviewService(
        primary_service=primary,
        retry_logger=logger,
        base_delay=1
    )

    result = service.evaluate("Makanan sangat lezat")

    assert primary.calls == 2
    assert result.grade == "B"
    assert delays == [1]

    log_lines = (
        tmp_path / "retry_logs.json"
    ).read_text(encoding="utf-8").splitlines()

    assert len(log_lines) == 2


# Pengujian 3: Layanan gagal hingga seluruh retry habis
def test_service_retries_exhausted(tmp_path, monkeypatch):
    primary = FailedReviewService()
    fallback = FakeFallbackService()
    logger = RetryLogger(str(tmp_path / "retry_logs.json"))

    monkeypatch.setattr(
        "app.business_logic.retry_review_service.time.sleep",
        lambda delay: None
    )

    service = RetryReviewService(
        primary_service=primary,
        fallback_service=fallback,
        max_retries=3,
        base_delay=0,
        retry_logger=logger
    )

    result = service.evaluate("Pelayanan restoran cukup baik")

    assert primary.calls == 4
    assert fallback.calls == 1
    assert "[FALLBACK]" in result.notes


# Pengujian 4: Fallback berhasil memberikan hasil
def test_fallback_success_and_json_logging(tmp_path, monkeypatch):
    primary = FailedReviewService()
    fallback = FakeFallbackService()
    logger = RetryLogger(str(tmp_path / "retry_logs.json"))

    monkeypatch.setattr(
        "app.business_logic.retry_review_service.time.sleep",
        lambda delay: None
    )

    service = RetryReviewService(
        primary_service=primary,
        fallback_service=fallback,
        max_retries=1,
        base_delay=0,
        retry_logger=logger
    )

    result = service.evaluate("Restoran bersih dan nyaman")

    assert isinstance(result, GradingSummary)
    assert result.grade == "C"
    assert result.similarity_score == 0.50
    assert "[FALLBACK]" in result.notes

    log_lines = (
        tmp_path / "retry_logs.json"
    ).read_text(encoding="utf-8").splitlines()

    fallback_log = json.loads(log_lines[-1])

    assert fallback_log["service_name"] == "FallbackReviewService"
    assert fallback_log["status"] == "success"
    assert fallback_log["fallback_activated"] is True
    assert fallback_log["timestamp"]
