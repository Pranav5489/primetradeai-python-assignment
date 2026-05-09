VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


class ValidationError(Exception):
    pass


class InputValidator:

    @staticmethod
    def validate_symbol(symbol):
        if not symbol or len(symbol.strip()) == 0:
            raise ValidationError("Symbol cannot be empty")

    @staticmethod
    def validate_side(side):
        if side.upper() not in VALID_SIDES:
            raise ValidationError(
                f"Side must be one of {VALID_SIDES}"
            )

    @staticmethod
    def validate_order_type(order_type):
        if order_type.upper() not in VALID_ORDER_TYPES:
            raise ValidationError(
                f"Order type must be one of {VALID_ORDER_TYPES}"
            )

    @staticmethod
    def validate_quantity(quantity):
        if quantity <= 0:
            raise ValidationError(
                "Quantity must be greater than 0"
            )

    @staticmethod
    def validate_price(order_type, price):
        if order_type.upper() == "LIMIT":
            if price is None:
                raise ValidationError(
                    "Price is required for LIMIT orders"
                )

            if price <= 0:
                raise ValidationError(
                    "Price must be greater than 0"
                )
