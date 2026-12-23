
from app.interfaces.review_service_interface import IReviewService
from app.schemas.review_evaluation_schema import GradingSummary


class FallbackReviewService(IReviewService):
    """
    Layanan cadangan untuk mengevaluasi ulasan pelanggan
    menggunakan logika lokal ketika layanan utama gagal.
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
            score = 0.90
            notes = "Fallback: ulasan menunjukkan kepuasan pelanggan."

        elif negative_count > positive_count:
            grade = "D"
            score = 0.30
            notes = "Fallback: ulasan menunjukkan keluhan pelanggan."

        elif positive_count > 0:
            grade = "B"
            score = 0.70
            notes = "Fallback: ulasan memiliki penilaian seimbang."

        else:
            grade = "C"
            score = 0.50
            notes = "Fallback: sentimen ulasan belum dapat ditentukan."

        return GradingSummary(
            grade=grade,
            similarity_score=score,
            notes=notes
        )
