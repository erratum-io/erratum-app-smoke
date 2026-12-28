"""Price a basket in integer cents."""

import fractions


def subtotal(lines: list[tuple[int, int]]) -> int:
    """Sum prices multiplied by quantities, rejecting negative inputs."""
    total = 0
    for price_cents, quantity in lines:
        if price_cents < 0 or quantity < 0:
            raise ValueError("prices and quantities must be nonnegative")
        total += price_cents * quantity
    return total
