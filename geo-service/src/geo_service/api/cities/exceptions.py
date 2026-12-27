from geo_service.exceptions import NotFoundError


class CityNotFound(NotFoundError):
    def __init__(self, id: int):
        super().__init__(f"City {id} not found")
