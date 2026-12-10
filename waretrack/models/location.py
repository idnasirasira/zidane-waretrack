from waretrack.validators import validate_non_empty, validate_positive_integer, validate_non_negative_integer


class WarehouseLocation:
    def __init__(self, location_id: str, name: str, capacity: int):
        self.location_id = validate_non_empty(location_id, "Location ID").upper()
        self.name = validate_non_empty(name, "Location name")
        self.capacity = validate_positive_integer(capacity)

    def can_store(self, current_quantity: int, incoming_quantity: int) -> bool:
        validate_non_negative_integer(current_quantity)
        validate_positive_integer(incoming_quantity)
        return current_quantity + incoming_quantity <= self.capacity
