
from app.interfaces.ai_evaluator_interface import IAIEvaluator
from app.schemas.review_evaluation_schema import GradingSummary


class AIEvaluatorService:
    """
    Service untuk menjalankan evaluasi ulasan pelanggan.

    Evaluator diberikan melalui dependency injection,
    sehingga implementasinya dapat diganti tanpa
    mengubah service ini.
    """

    def __init__(self, evaluator: IAIEvaluator):
        self.evaluator = evaluator

    def evaluate_review(self, review: str) -> GradingSummary:
        """
        Memproses ulasan pelanggan melalui interface evaluator.
        """

        if not review or not review.strip():
            raise ValueError("Ulasan pelanggan tidak boleh kosong.")

        result = self.evaluator.evaluate(review)

        # Validasi ulang hasil evaluasi sebelum digunakan.
        if isinstance(result, GradingSummary):
            return result

        return GradingSummary.model_validate(result)
