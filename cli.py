"""Command Line Interface for the Trading Bot using Typer and Pydantic."""

import sys
from typing import Optional, Dict, Any

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from pydantic import ValidationError as PydanticValidationError
from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.models import OrderRequest, OrderSide, OrderType
from bot.exceptions import ConfigError
from bot.logging_config import setup_logger

app = typer.Typer(
    help="Binance Futures Testnet Trading Bot",
    add_completion=False,
    no_args_is_help=True
)

console = Console()
logger = setup_logger()

def print_summary(order_req: OrderRequest) -> None:
    """Print the order request summary in a nicely formatted table."""
    table = Table(title="Order Request Summary", show_header=True, header_style="bold magenta")

    table.add_column("Field", style="cyan", no_wrap=True)
    table.add_column("Value", style="green")

    table.add_row("Symbol", order_req.symbol)
    table.add_row("Side", order_req.side.value)
    table.add_row("Order Type", order_req.order_type.value)
    table.add_row("Quantity", str(order_req.quantity))

    if order_req.price is not None:
        table.add_row("Price", str(order_req.price))

    console.print(table)
    console.print()

def print_response(response: Dict[str, Any]) -> None:
    """Print the API response in a formatted table."""
    table = Table(title="Order Response Details", show_header=True, header_style="bold magenta")

    table.add_column("Field", style="cyan", no_wrap=True)
    table.add_column("Value", style="green")

    table.add_row("Order ID", str(response.get("orderId", "N/A")))
    table.add_row("Status", str(response.get("status", "N/A")))
    table.add_row("Executed Qty", str(response.get("executedQty", "N/A")))

    avg_price = response.get("avgPrice")
    if avg_price and float(avg_price) > 0:
        table.add_row("Average Price", str(avg_price))

    console.print(table)
    console.print()

@app.command()
def place_order(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading symbol (e.g., BTCUSDT)", prompt=True),
    side: OrderSide = typer.Option(..., "--side", help="Order side: BUY or SELL", prompt=True),
    order_type: OrderType = typer.Option(..., "--type", "-t", help="Order type: MARKET or LIMIT", prompt=True),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Order quantity", prompt=True),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Price (required for LIMIT orders)")
) -> None:
    """
    Place a MARKET or LIMIT order on Binance Futures Testnet.
    You can provide arguments or run interactively!
    """
    try:
        # Validate inputs using Pydantic
        # If order is LIMIT and price is not provided, prompt for it
        if order_type == OrderType.LIMIT and price is None:
            price = typer.prompt("Please enter the LIMIT price", type=float)

        order_req = OrderRequest(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        console.print(Panel.fit("[bold blue]Starting Trading Bot[/bold blue]", border_style="blue"))
        print_summary(order_req)

        # Initialize client
        with console.status("[bold green]Connecting to Binance Testnet...[/bold green]"):
            binance_client = BinanceFuturesClient()
            client = binance_client.get_client()

        # Initialize order manager
        order_manager = OrderManager(client, logger)

        # Place order
        with console.status("[bold yellow]Placing Order...[/bold yellow]"):
            response = order_manager.place_order(order_req)

        print_response(response)
        console.print(Panel.fit("[bold green]✅ SUCCESS: Order placed successfully.[/bold green]", border_style="green"))

    except PydanticValidationError as e:
        console.print("[bold red]❌ Validation Error:[/bold red]")
        for err in e.errors():
            console.print(f"  - [yellow]{err['loc'][0]}[/yellow]: {err['msg']}")
        logger.warning(f"Validation Error: {e.errors()}")
        raise typer.Exit(code=1)
    except ConfigError as e:
        console.print(f"[bold red]❌ Configuration Error:[/bold red] {e}")
        logger.error(f"Configuration Error: {e}")
        raise typer.Exit(code=1)
    except BinanceAPIException as e:
        console.print(f"[bold red]❌ Binance API Error:[/bold red] {e.message} (Code: {e.code})")
        console.print("Please check your API credentials, testnet funds, and order parameters.")
        raise typer.Exit(code=1)
    except RequestException as e:
        console.print(f"[bold red]❌ Network Error:[/bold red] Failed to connect to Binance API. Please check your internet connection.")
        logger.error(f"Network Error: {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[bold red]❌ Unexpected Error:[/bold red] {str(e)}")
        logger.error(f"Unexpected Error: {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
