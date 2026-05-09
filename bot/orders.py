from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException


class OrderManager:

    def __init__(self, client, logger):
        self.client = client
        self.logger = logger

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):
        try:
            self.logger.info(
                f"Sending MARKET order | "
                f"Symbol={symbol} Side={side} Qty={quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            self.logger.info(f"Order Response: {response}")

            return response

        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e}")
            raise

        except RequestException as e:
            self.logger.error(f"Network Error: {e}")
            raise

        except Exception as e:
            self.logger.error(f"Unexpected Error: {e}")
            raise

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):
        try:
            self.logger.info(
                f"Sending LIMIT order | "
                f"Symbol={symbol} Side={side} "
                f"Qty={quantity} Price={price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            self.logger.info(f"Order Response: {response}")

            return response

        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e}")
            raise

        except RequestException as e:
            self.logger.error(f"Network Error: {e}")
            raise

        except Exception as e:
            self.logger.error(f"Unexpected Error: {e}")
            raise
