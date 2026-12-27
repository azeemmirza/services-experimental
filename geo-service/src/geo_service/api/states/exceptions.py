from geo_service.exceptions import ConflictError, InvalidReferenceError, NotFoundError


class StateNotFound(NotFoundError):
    def __init__(self, id: int):
        super().__init__(f"State {id} not found")


class UnknownState(InvalidReferenceError):
    def __init__(self, id: int):
        super().__init__(f"State {id} does not exist")


class StateNotInCountry(InvalidReferenceError):
    def __init__(self, state_id: int, country_id: int):
        super().__init__(f"State {state_id} is not in country {country_id}")


class StateHasCities(ConflictError):
    def __init__(self, id: int):
        super().__init__(f"Cannot change the country of state {id} because it has cities")
