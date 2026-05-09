"""Custom exceptions for the trading bot."""

class TradingBotError(Exception):
    """Base exception for all trading bot errors."""
    pass

class ValidationError(TradingBotError):
    """Raised when user input validation fails."""
    pass

class ConfigError(TradingBotError):
    """Raised when configuration or environment variables are missing/invalid."""
    pass
