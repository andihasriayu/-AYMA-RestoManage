
from typing import Literal

from pydantic import BaseModel, Field


class GradingSummary(BaseModel):
    """
    Schema hasil evaluasi ulasan pelanggan restoran.
    """

    grade: Literal["A", "B", "C", "D"] = Field(
        description="Nilai evaluasi ulasan pelanggan"
    )

    similarity_score: float = Field(
        ge=0.0,
        le=1.0,
        description="Skor evaluasi antara 0.0 sampai 1.0"
    )

    notes: str = Field(
        min_length=1,
        description="Catatan hasil evaluasi ulasan pelanggan"
    )
