from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, create_model

MAX_INT = 2**63 - 1  # SQLite's largest integer

Id = Annotated[int, Field(ge=1, le=MAX_INT)]
Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]
Text = Annotated[str, StringConstraints(strip_whitespace=True, max_length=255)]
Population = Annotated[int, Field(ge=0, le=MAX_INT)]
Latitude = Annotated[float, Field(ge=-90, le=90)]
Longitude = Annotated[float, Field(ge=-180, le=180)]


class Input(BaseModel):
    # Reject unknown fields so that typos fail instead of being silently dropped.
    model_config = ConfigDict(extra="forbid")


class Page[T](BaseModel):
    items: list[T]
    total: int
    limit: int
    offset: int


class Pagination(BaseModel):
    limit: int
    offset: int


def partial(name: str, model: type[BaseModel]) -> type[BaseModel]:
    """Build a PATCH schema: every field may be omitted, but keeps its own validation.

    Defaults are not validated, so an explicit null is still rejected for required fields.
    Read the result with `model_dump(exclude_unset=True)`.
    """
    fields: dict[str, Any] = {}
    for key, field in model.model_fields.items():
        annotation = field.annotation
        if field.metadata:
            annotation = Annotated[annotation, *field.metadata]
        fields[key] = (annotation, None)
    return create_model(name, __config__=model.model_config, **fields)
