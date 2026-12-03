class WarehouseError(Exception):
    """Base exception for all warehouse errors"""

class ValidationError(WarehouseError):
    """Exception raised for validation errors"""

class DuplicateProductError(ValidationError):
    """Exception raised for duplicate product errors"""

class ProductNotFoundError(ValidationError):
    """Exception raised for product not found errors"""

class InsufficientStockError(ValidationError):
    """Exception raised for insufficient stock errors"""