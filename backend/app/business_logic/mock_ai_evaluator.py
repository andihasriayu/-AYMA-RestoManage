
from app.interfaces.ai_evaluator_interface import IAIEvaluator
from app.schemas.review_evaluation_schema import GradingSummary


class MockAIEvaluator(IAIEvaluator):
    """
    Implementasi simulasi AI untuk mengevaluasi
    ulasan pelanggan restoran.
    """

    def evaluate(self, review: str) -> GradingSummary:
        review_text = review.strip().lower()

        if not review_text:
            raise ValueError("Ulasan pelanggan tidak boleh kosong.")

        positive_keywords = [
            "enak",
            "lezat",
            "ramah",
            "cepat",
            "bersih",
            "puas",
            "bagus",
            "mantap"
        ]

        negative_keywords = [
            "buruk",
            "lambat",
            "mahal",
            "kotor",
            "kecewa",
            "tidak enak",
            "tidak puas"
        ]

        positive_count = sum(
            keyword in review_text
            for keyword in positive_keywords
        )

        negative_count = sum(
            keyword in review_text
            for keyword in negative_keywords
        )

        if positive_count > negative_count:
            grade = "A"
            similarity_score = 0.90
            notes = "Ulasan menunjukkan tingkat kepuasan pelanggan yang baik."

        elif positive_count == negative_count and positive_count > 0:
            grade = "B"
            similarity_score = 0.70
            notes = "Ulasan memiliki penilaian positif dan negatif yang seimbang."

        elif negative_count > 0:
            grade = "D"
            similarity_score = 0.30
            notes = "Ulasan menunjukkan adanya keluhan atau ketidakpuasan pelanggan."

        else:
            grade = "C"
            similarity_score = 0.50
            notes = "Ulasan belum menunjukkan sentimen yang cukup jelas."

        return GradingSummary(
            grade=grade,
            similarity_score=similarity_score,
            notes=notes
        )
