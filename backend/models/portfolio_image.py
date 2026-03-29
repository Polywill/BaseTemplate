from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class PortfolioImage(SQLModel, table=True):
    """Metadata for an image file stored on disk under data/uploads/."""

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(default="", max_length=200)
    file_name: str = Field(max_length=255, unique=True, index=True)
    sort_order: int = Field(default=0)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )
