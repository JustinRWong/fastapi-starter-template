"""
This module provides an HTTPX async client for making asynchronous HTTP requests.

See https://www.python-httpx.org/async/ for more details.
"""
from httpx import AsyncClient

HTTPX_ASYNC_CLIENT = AsyncClient()
"""
This global async client can be reused everywhere as a replacement of the requests library.

When you create an instance of httpx.AsyncClient, it maintains a connection pool that
allows for efficient reuse of connections. This means that multiple requests can be made
using the same client instance, and the underlying connections will be reused whenever possible,
resulting in improved performance.

The connection pool in httpx.AsyncClient:
- manages the lifecycle of connections
- handles connection reuse
- provides connection pooling features such as connection timeouts, connection limits, and connection pooling strategies.

So, similar to requests.Session, httpx.AsyncClient provides connection pooling functionality to optimize the handling of HTTP requests and improve performance.
"""