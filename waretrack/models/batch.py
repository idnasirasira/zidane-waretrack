from datetime import datetime, timezone
from uuid import uuid4

from waretrack.exceptions import InsufficientStockError, ValidationError
from waretrack.validators import validate_non_empty, validate_non_negative_integer, validate_positive_integer


class InventoryBatch:
    """Represent one delivery; quantity may reach zero after dispatch."""

    def __init__(self, product_sku: str, quantity: int, location_id: str | None = None,
                 *, batch_id: str | None = None, received_at: datetime | None = None):
        self.batch_id = batch_id or str(uuid4())
        self.product_sku = validate_non_empty(product_sku, "SKU").upper()
        self.location_id = location_id
        timestamp = received_at if received_at is not None else datetime.now(timezone.utc)
        if timestamp.utcoffset() is None:
            raise ValidationError("Batch timestamp must be timezone-aware.")
        self.received_at = timestamp.astimezone(timezone.utc)
        # A reconstructed database batch may already be depleted.
        self._quantity = (validate_positive_integer(quantity) if batch_id is None
                          else validate_non_negative_integer(quantity))

    @property
    def quantity(self) -> int:
        return self._quantity

    def deduct(self, quantity: int):
        validate_positive_integer(quantity)
        if quantity > self._quantity:
            raise InsufficientStockError("Insufficient stock in this batch.")
        self._quantity -= quantity
