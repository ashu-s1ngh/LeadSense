import ipaddress
from urllib.parse import urlsplit


PRIVATE_HOST_SUFFIXES = (
    ".corp",
    ".example",
    ".home",
    ".internal",
    ".invalid",
    ".lan",
    ".local",
    ".localdomain",
    ".localhost",
    ".test",
)


def is_public_https_url(url: str) -> bool:
    """Accept HTTPS links to public DNS names or globally routable IP addresses."""
    try:
        parts = urlsplit(url)
    except ValueError:
        return False
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
        return False

    host = parts.hostname.lower().rstrip(".")
    if not host or host == "localhost" or host.endswith(PRIVATE_HOST_SUFFIXES):
        return False
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        return "." in host
    return address.is_global
