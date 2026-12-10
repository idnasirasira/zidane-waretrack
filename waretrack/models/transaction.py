from abc import ABC, abstractmethod
from datetime import datetime, timezone
from uuid import uuid4

from waretrack.validators import validate_non_empty, validate_positive_integer


class Transaction(ABC):
    """Common fields and interface for stock movements."""

    def __init__(self, product_sku: str, quantity: int, reference: str = "Unspecified"):
        self.transaction_id = str(uuid4())
        self.product_sku = validate_non_empty(product_sku, "SKU").upper()
        self.quantity = validate_positive_integer(quantity)
        self.reference = validate_non_empty(reference, "Reference")
        self.created_at = datetime.now(timezone.utc)

    @abstractmethod
    def stock_change(self) -> int:
        """Return signed quantity for the movement."""

    @property
    def movement_type(self) -> str:
        return "IN" if self.stock_change() > 0 else "OUT"


class StockIn(Transaction):
    def stock_change(self) -> int:
        return self.quantity


class StockOut(Transaction):
    def stock_change(self) -> int:
        return -self.quantity
