from typing import Annotated

from fastapi import Depends

from geo_service.api.languages.exceptions import LanguageNotFound
from geo_service.api.languages.models import Language
from geo_service.dependencies import IdPath, SessionDep


def get_language(id: IdPath, session: SessionDep) -> Language:
    language = session.get(Language, id)
    if language is None:
        raise LanguageNotFound(id)
    return language


LanguageDep = Annotated[Language, Depends(get_language)]
