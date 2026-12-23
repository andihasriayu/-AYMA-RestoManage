
import pytest
from pydantic import ValidationError

from app.business_logic.ai_evaluator_service import AIEvaluatorService
from app.business_logic.mock_ai_evaluator import MockAIEvaluator
from app.interfaces.ai_evaluator_interface import IAIEvaluator
from app.schemas.review_evaluation_schema import GradingSummary


# Pengujian 1: Evaluasi berhasil
def test_ai_evaluation_success():
    evaluator = MockAIEvaluator()
    service = AIEvaluatorService(evaluator)

    result = service.evaluate_review(
        "Makanan sangat enak dan pelayanan ramah"
    )

    assert result.grade == "A"
    assert result.similarity_score == 0.90
    assert result.notes != ""


# Pengujian 2: Output sesuai schema Pydantic
def test_ai_evaluation_output_schema():
    evaluator = MockAIEvaluator()
    service = AIEvaluatorService(evaluator)

    result = service.evaluate_review(
        "Restoran bersih dan makanan lezat"
    )

    assert isinstance(result, GradingSummary)
    assert result.grade in ["A", "B", "C", "D"]
    assert 0.0 <= result.similarity_score <= 1.0
    assert isinstance(result.notes, str)


# Evaluator palsu untuk menguji output tidak valid
class InvalidAIEvaluator(IAIEvaluator):
    def evaluate(self, review: str) -> GradingSummary:
        return {
            "grade": "E",
            "similarity_score": 1.5,
            "notes": ""
        }


# Pengujian 3: Output tidak valid ditolak Pydantic
def test_ai_evaluation_invalid_output():
    evaluator = InvalidAIEvaluator()
    service = AIEvaluatorService(evaluator)

    with pytest.raises(ValidationError):
        service.evaluate_review("Makanan enak")


# Evaluator alternatif untuk membuktikan implementasi bisa diganti
class AlternativeAIEvaluator(IAIEvaluator):
    def evaluate(self, review: str) -> GradingSummary:
        return GradingSummary(
            grade="B",
            similarity_score=0.75,
            notes="Evaluasi menggunakan implementasi alternatif."
        )


# Pengujian 4: Pergantian implementasi evaluator
def test_ai_evaluator_implementation_can_be_replaced():
    evaluator = AlternativeAIEvaluator()
    service = AIEvaluatorService(evaluator)

    result = service.evaluate_review(
        "Pelayanan restoran cukup baik"
    )

    assert result.grade == "B"
    assert result.similarity_score == 0.75
    assert result.notes == "Evaluasi menggunakan implementasi alternatif."
