"""Deskline A3innuva SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineA3innuvaClient, BoundA3innuvaConsumer, __version__
from .async_client import AsyncBoundA3innuvaConsumer, AsyncDesklineA3innuvaClient
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundA3innuvaConsumer",
    "AsyncDesklineA3innuvaClient",
    "BoundA3innuvaConsumer",
    "DesklineA3innuvaClient",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]
