import argparse
from rich.console import Console
from rich.table import Table

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import (
    InputValidator,
    ValidationError
)
from bot.logging_config import setup_logger


console = Console()


def print_summary(args):
    table = Table(title="Order Request Summary")

    table.add_column("Field")
    table.add_column("Value")

    table.add_row("Symbol", args.symbol)
    table.add_row("Side", args.side)
    table.add_row("Order Type", args.type)
    table.add_row("Quantity", str(args.quantity))

    if args.price:
        table.add_row("Price", str(args.price))

    console.print(table)


def print_response(response):
    table = Table(title="Order Response")

    table.add_column("Field")
    table.add_column("Value")

    table.add_row("Order ID", str(response.get("orderId")))
    table.add_row("Status", str(response.get("status")))
    table.add_row(
        "Executed Qty",
        str(response.get("executedQty"))
    )

    avg_price = response.get("avgPrice")

    if avg_price:
        table.add_row("Average Price", str(avg_price))

    console.print(table)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading symbol (e.g., BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price required for LIMIT orders"
    )

    args = parser.parse_args()

    log_file = (
        "logs/market_order.log"
        if args.type.upper() == "MARKET"
        else "logs/limit_order.log"
    )

    logger = setup_logger(log_file)

    try:

        InputValidator.validate_symbol(args.symbol)
        InputValidator.validate_side(args.side)
        InputValidator.validate_order_type(args.type)
        InputValidator.validate_quantity(args.quantity)
        InputValidator.validate_price(
            args.type,
            args.price
        )

        print_summary(args)

        client = BinanceFuturesClient().get_client()

        order_manager = OrderManager(client, logger)

        if args.type.upper() == "MARKET":

            response = order_manager.place_market_order(
                symbol=args.symbol.upper(),
                side=args.side.upper(),
                quantity=args.quantity
            )

        else:

            response = order_manager.place_limit_order(
                symbol=args.symbol.upper(),
                side=args.side.upper(),
                quantity=args.quantity,
                price=args.price
            )

        print_response(response)

        console.print(
            "[green]SUCCESS: Order placed successfully.[/green]"
        )

    except ValidationError as e:
        console.print(f"[red]Validation Error: {e}[/red]")
        logger.error(f"Validation Error: {e}")

    except Exception as e:
        console.print(f"[red]Failed: {e}[/red]")
        logger.error(f"Application Error: {e}")


if __name__ == "__main__":
    main()
