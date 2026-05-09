"""Order placement logic for Binance Futures."""

import logging
from typing import Dict, Any
from binance.client import Client
from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException

from bot.models import OrderRequest, OrderType

class OrderManager:
    """Manages order placements on Binance Futures Testnet."""

    def __init__(self, client: Client, logger: logging.Logger) -> None:
        """
        Initialize the OrderManager.

        Args:
            client: Initialized Binance Client.
            logger: Configured logger instance.
        """
        self.client = client
        self.logger = logger

    def place_order(self, order_req: OrderRequest) -> Dict[str, Any]:
        """
        Place an order (MARKET or LIMIT) based on the validated OrderRequest.

        Args:
            order_req: The validated OrderRequest model.

        Returns:
            API response dictionary.
        """
        try:
            self.logger.info(
                f"Sending {order_req.order_type.value} order request | "
                f"Symbol={order_req.symbol} Side={order_req.side.value} "
                f"Qty={order_req.quantity} Price={order_req.price}"
            )

            kwargs = {
                "symbol": order_req.symbol,
                "side": order_req.side.value,
                "type": order_req.order_type.value,
                "quantity": order_req.quantity
            }

            if order_req.order_type == OrderType.LIMIT:
                kwargs["price"] = order_req.price
                kwargs["timeInForce"] = "GTC"

            response = self.client.futures_create_order(**kwargs)

            self.logger.info(f"{order_req.order_type.value} order successful | Response: {response}")
            return response

        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error during order placement: {e.message} (Code: {e.code})")
            raise
        except RequestException as e:
            self.logger.error(f"Network Error during order placement: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected Error during order placement: {e}")
            raise
