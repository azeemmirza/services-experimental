from sqlalchemy.orm import Session

from geo_service.api.languages.models import Language
from geo_service.api.languages.schemas import LanguageIn, LanguagePatch
from geo_service.core.repository import save


def create(session: Session, body: LanguageIn) -> Language:
    return save(session, Language(), body.model_dump())


def replace(session: Session, language: Language, body: LanguageIn) -> Language:
    return save(session, language, body.model_dump())


def update(session: Session, language: Language, body: LanguagePatch) -> Language:
    return save(session, language, body.model_dump(exclude_unset=True))
