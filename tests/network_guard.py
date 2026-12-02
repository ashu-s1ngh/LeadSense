import socket

LOOPBACK = {"127.0.0.1", "::1", "localhost"}


def block_network(set_attribute=setattr):
    """Fail loudly at any reach for the network. Loopback stays open: asyncio needs it on Windows.
    The tests' fixture hands it `monkeypatch.setattr`, which takes every patch back after the test; a probe script
    calls `block_network()` before anything else and keeps the patches for its whole run."""
    real_connect = socket.socket.connect
    real_connect_ex = socket.socket.connect_ex
    real_sendto = socket.socket.sendto
    real_sendmsg = getattr(socket.socket, "sendmsg", None)
    real_getaddrinfo = socket.getaddrinfo
    real_gethostbyname = socket.gethostbyname
    real_gethostbyname_ex = socket.gethostbyname_ex
    real_gethostbyaddr = socket.gethostbyaddr
    real_getnameinfo = socket.getnameinfo

    def connect(self, address):
        if isinstance(address, tuple) and address[0] not in LOOPBACK:
            raise RuntimeError(f"network access is blocked in tests: {address!r}")
        return real_connect(self, address)

    def connect_ex(self, address):
        if isinstance(address, tuple) and address[0] not in LOOPBACK:
            raise RuntimeError(f"network access is blocked in tests: {address!r}")
        return real_connect_ex(self, address)

    def sendto(self, data, *args):  # `sendto(data, address)` or `sendto(data, flags, address)`: the address is the last
        address = args[-1] if args else None
        if isinstance(address, tuple) and address[0] not in LOOPBACK:
            raise RuntimeError(f"network access is blocked in tests: {address!r}")
        return real_sendto(self, data, *args)

    if real_sendmsg is not None:
        def sendmsg(self, buffers, *args):  # `sendmsg(buffers[, ancdata[, flags[, address]]])`: no address on a connected socket
            address = args[2] if len(args) == 3 else None
            if isinstance(address, tuple) and address[0] not in LOOPBACK:
                raise RuntimeError(f"network access is blocked in tests: {address!r}")
            return real_sendmsg(self, buffers, *args)

    def getaddrinfo(host, *args, **kwargs):
        if host not in LOOPBACK and host is not None:
            raise RuntimeError(f"DNS lookup is blocked in tests: {host!r}")
        return real_getaddrinfo(host, *args, **kwargs)

    def gethostbyname(host):
        if host not in LOOPBACK and host is not None:
            raise RuntimeError(f"DNS lookup is blocked in tests: {host!r}")
        return real_gethostbyname(host)

    def gethostbyname_ex(host):
        if host not in LOOPBACK and host is not None:
            raise RuntimeError(f"DNS lookup is blocked in tests: {host!r}")
        return real_gethostbyname_ex(host)

    def gethostbyaddr(host):
        if host not in LOOPBACK and host is not None:
            raise RuntimeError(f"DNS lookup is blocked in tests: {host!r}")
        return real_gethostbyaddr(host)

    def getnameinfo(sockaddr, flags):  # the name of an address: the host is the first of `sockaddr`
        host = sockaddr[0]
        if host not in LOOPBACK and host is not None:
            raise RuntimeError(f"DNS lookup is blocked in tests: {host!r}")
        return real_getnameinfo(sockaddr, flags)

    set_attribute(socket.socket, "connect", connect)
    set_attribute(socket.socket, "connect_ex", connect_ex)
    set_attribute(socket.socket, "sendto", sendto)
    if real_sendmsg is not None:
        set_attribute(socket.socket, "sendmsg", sendmsg)
    set_attribute(socket, "getaddrinfo", getaddrinfo)
    set_attribute(socket, "gethostbyname", gethostbyname)
    set_attribute(socket, "gethostbyname_ex", gethostbyname_ex)
    set_attribute(socket, "gethostbyaddr", gethostbyaddr)
    set_attribute(socket, "getnameinfo", getnameinfo)
