from geo_service.exceptions import InvalidReferenceError, NotFoundError


class CountryNotFound(NotFoundError):
    def __init__(self, id: int):
        super().__init__(f"Country {id} not found")


class UnknownCountry(InvalidReferenceError):
    def __init__(self, id: int):
        super().__init__(f"Country {id} does not exist")
