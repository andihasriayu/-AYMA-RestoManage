
from app.interfaces.review_service_interface import IReviewService
from app.business_logic.ai_evaluator_service import AIEvaluatorService
from app.business_logic.mock_ai_evaluator import MockAIEvaluator
from app.schemas.review_evaluation_schema import GradingSummary

class PrimaryReviewService(IReviewService):
    """
    Layanan utama untuk mengevaluasi ulasan pelanggan.
    """

    def __init__(self):
        evaluator = MockAIEvaluator()
        self.ai_service = AIEvaluatorService(evaluator)

    def evaluate(self, review: str) -> GradingSummary:
        """
        Menjalankan evaluasi menggunakan layanan AI utama.
        """
        return self.ai_service.evaluate_review(review)