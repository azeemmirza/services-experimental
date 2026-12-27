from geo_service.exceptions import InvalidReferenceError, NotFoundError


class LanguageNotFound(NotFoundError):
    def __init__(self, id: int):
        super().__init__(f"Language {id} not found")


class UnknownLanguage(InvalidReferenceError):
    def __init__(self, id: int):
        super().__init__(f"Language {id} does not exist")
