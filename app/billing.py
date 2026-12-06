"""Order billing utilities used to exercise unit tests and CI/CD failure scenarios."""
from dataclasses import dataclass


@dataclass(frozen=True)
class LineItem:
    """Single order line item."""

    name: str
    unit_price: float
    quantity: int = 1


def calculate_subtotal(items: list[LineItem]) -> float:
    """Return total before discounts and tax."""
    for item in items:
        if item.unit_price < 0 or item.quantity < 0:
            raise ValueError("Item price and quantity must be non-negative")
    return round(sum(item.unit_price * item.quantity for item in items), 2)


def apply_discount(amount: float, percent: float) -> float:
    """Apply a percentage discount (0-100) to an amount."""
    if not 0 <= percent <= 100:
        raise ValueError("Discount percent must be between 0 and 100")
    return round(amount * (1 - percent / 100), 2)


def split_amount(total: float, parts: int) -> float:
    """Split a total evenly across `parts` payers."""
    if parts <= 0:
        raise ValueError("parts must be positive")
    return total / parts


def calculate_order_total(items: list[LineItem], discount_percent: float = 0.0, tax_rate: float = 0.0) -> float:
    """Compute final total after discount and tax."""
    if tax_rate < 0:
        raise ValueError("tax_rate must be non-negative")
    discounted = apply_discount(calculate_subtotal(items), discount_percent)
    return round(discounted * (1 + tax_rate), 2)
