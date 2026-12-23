
from abc import ABC, abstractmethod

from app.schemas.review_evaluation_schema import GradingSummary

class IAIEvaluator(ABC):
    """
    Abstract interface untuk layanan evaluasi AI.
    """

    @abstractmethod
    def evaluate(self, review: str) -> GradingSummary:
        """
        Mengevaluasi ulasan pelanggan dan menghasilkan
        hasil evaluasi terstruktur.
        """
        pass