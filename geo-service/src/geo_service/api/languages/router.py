from fastapi import APIRouter, status

from geo_service.api.languages import repository, service
from geo_service.api.languages.dependencies import LanguageDep
from geo_service.api.languages.schemas import LanguageIn, LanguageOut, LanguagePatch
from geo_service.core.schemas import Page
from geo_service.dependencies import PaginationDep, Search, SessionDep

router = APIRouter(prefix="/languages", tags=["languages"])


@router.get("", response_model=Page[LanguageOut])
def list_languages(
    session: SessionDep,
    page: PaginationDep,
    q: Search = None,
    code: str | None = None,
    country_code: str | None = None,
):
    return repository.search(
        session,
        page,
        q=q,
        code=code,
        country_code=country_code,
    )


@router.get("/{id}", response_model=LanguageOut)
def get_language(language: LanguageDep):
    return language


@router.post("", response_model=LanguageOut, status_code=status.HTTP_201_CREATED)
def create_language(body: LanguageIn, session: SessionDep):
    return service.create(session, body)


@router.put("/{id}", response_model=LanguageOut)
def replace_language(language: LanguageDep, body: LanguageIn, session: SessionDep):
    return service.replace(session, language, body)


@router.patch("/{id}", response_model=LanguageOut)
def update_language(language: LanguageDep, body: LanguagePatch, session: SessionDep):
    return service.update(session, language, body)
