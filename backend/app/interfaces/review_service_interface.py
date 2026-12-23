
from abc import ABC, abstractmethod

from app.schemas.review_evaluation_schema import GradingSummary


class IReviewService(ABC):
    """
    Interface untuk layanan evaluasi ulasan pelanggan.
    """

    @abstractmethod
    def evaluate(self, review: str) -> GradingSummary:
        """
        Melakukan evaluasi terhadap ulasan pelanggan.
        """
        pass
