from sqlalchemy.orm import Mapped, mapped_column

from geo_service.database import Base


class Language(Base):
    __tablename__ = "languages"

    id: Mapped[int] = mapped_column(primary_key=True)
    # ISO 639-1 code where one exists, otherwise ISO 639-3.
    code: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str] = mapped_column(index=True)
