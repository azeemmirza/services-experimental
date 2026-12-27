from typing import Annotated

from pydantic import ConfigDict, StringConstraints

from geo_service.core.schemas import Input, Name, partial

LanguageCode = Annotated[str, StringConstraints(to_lower=True, pattern=r"^[A-Za-z]{2,3}$")]


class LanguageIn(Input):
    code: LanguageCode
    name: Name


LanguagePatch = partial("LanguagePatch", LanguageIn)


class LanguageOut(LanguageIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
