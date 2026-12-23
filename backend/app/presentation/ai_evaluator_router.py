
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.business_logic.ai_evaluator_service import AIEvaluatorService
from app.business_logic.mock_ai_evaluator import MockAIEvaluator
from app.business_logic.primary_review_service import PrimaryReviewService
from app.business_logic.fallback_review_service import FallbackReviewService
from app.business_logic.retry_review_service import RetryReviewService
from app.business_logic.retry_logger import RetryLogger

from app.schemas.review_evaluation_schema import GradingSummary


router = APIRouter(
    prefix="/reviews",
    tags=["AI Review Evaluator"]
)


class ReviewEvaluationRequest(BaseModel):
    review: str = Field(
        min_length=1,
        description="Ulasan pelanggan restoran"
    )


def get_ai_evaluator_service() -> AIEvaluatorService:
    """
    Dependency injection untuk evaluator Materi 7.
    """
    evaluator = MockAIEvaluator()
    return AIEvaluatorService(evaluator)


def get_retry_review_service() -> RetryReviewService:
    """
    Dependency injection untuk layanan retry dan fallback.
    """
    primary_service = PrimaryReviewService()
    fallback_service = FallbackReviewService()
    retry_logger = RetryLogger()

    return RetryReviewService(
        primary_service=primary_service,
        fallback_service=fallback_service,
        max_retries=3,
        base_delay=1.0,
        retry_logger=retry_logger
    )


@router.post(
    "/evaluate",
    response_model=GradingSummary,
    summary="Evaluasi ulasan pelanggan"
)
def evaluate_review(
    request: ReviewEvaluationRequest,
    service: AIEvaluatorService = Depends(get_ai_evaluator_service)
):
    """
    Endpoint evaluasi ulasan pelanggan menggunakan evaluator Materi 7.
    """
    try:
        return service.evaluate_review(request.review)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.post(
    "/evaluate-with-retry",
    response_model=GradingSummary,
    summary="Evaluasi ulasan dengan Retry dan Fallback"
)
def evaluate_review_with_retry(
    request: ReviewEvaluationRequest,
    service: RetryReviewService = Depends(get_retry_review_service)
):
    """
    Endpoint evaluasi ulasan dengan mekanisme retry,
    exponential backoff, dan fallback service.
    """
    try:
        return service.evaluate(request.review)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Layanan evaluasi tidak tersedia: {str(error)}"
        )
