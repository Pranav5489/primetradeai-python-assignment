"""Binance API client wrapper."""

import os
from typing import Optional
from dotenv import load_dotenv
from binance.client import Client
from bot.exceptions import ConfigError

class BinanceFuturesClient:
    """Wrapper for the Binance API Client configured for Futures Testnet."""

    def __init__(self) -> None:
        """Initialize the client with credentials from environment variables."""
        load_dotenv()
        
        self.api_key: Optional[str] = os.getenv("BINANCE_API_KEY")
        self.api_secret: Optional[str] = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ConfigError("API credentials not found in .env file. Please set BINANCE_API_KEY and BINANCE_API_SECRET.")

        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True
        )

        # Ensure it hits the Futures Testnet API
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def get_client(self) -> Client:
        """
        Get the initialized Binance client.

        Returns:
            Binance Client instance.
        """
        return self.client
