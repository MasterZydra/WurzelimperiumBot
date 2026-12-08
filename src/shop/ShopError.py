# author    lzapps-bit
# date      2026 12 07

class ShopError(Exception):
    """Raised if anything shop-related is not working as intended."""

class FullInventoryError(ShopError):
    """Raised if you try to buy items with a full inventory."""

class InsufficientFundsError(ShopError):
    """Raised if you try to buy items with not enough money."""