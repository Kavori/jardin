"""The proxy that is the only way of a test session to the network.

The firewall of the guest refuses every connection of a session user that leaves the guest.
"""

import re
import select
import socket
import struct
import threading

HOSTS = {
    "claude": ["api.anthropic.com", "claude.ai", "platform.claude.com"],
    "grok": [".x.ai", ".grok.com"],
    "inspect": ["registry.npmjs.org"]}


def host_allowed(host, port, allowed):
    """Return whether the proxy opens a connection to a host."""
    host = host.lower().rstrip(".")
    return port == 443 and any(host == a or (a.startswith(".") and host.endswith(a)) for a in allowed)


def server_name(data):
    """Return the server name of a TLS ClientHello, None when the message is not complete, or "" without a name."""
    hello, rest = b"", data
    while len(rest) >= 5:
        kind, _, size = struct.unpack("!BHH", rest[:5])
        if kind != 22:
            return ""
        if len(rest) < 5 + size:
            hello += rest[5:]
            break
        hello, rest = hello + rest[5:5 + size], rest[5 + size:]
    if len(hello) < 4 or len(hello) < 4 + int.from_bytes(hello[1:4], "big"):
        return None
    if hello[0] != 1:
        return ""
    try:
        at = 38
        at += 1 + hello[at]
        at += 2 + int.from_bytes(hello[at:at + 2], "big")
        at += 1 + hello[at]
        end = at + 2 + int.from_bytes(hello[at:at + 2], "big")
        at += 2
        while at < end:
            kind, size = struct.unpack("!HH", hello[at:at + 4])
            if kind == 0:
                length = int.from_bytes(hello[at + 7:at + 9], "big")
                return hello[at + 9:at + 9 + length].decode("ascii").lower()
            at += 4 + size
    except (IndexError, struct.error, UnicodeDecodeError):
        return ""
    return ""


class Proxy:
    """A proxy on this machine that opens TLS connections to the named hosts only.

    The name in the TLS handshake must be the name of the request. What a program sends inside TLS stays hidden.
    """

    def __init__(self, allowed, log):
        self.allowed, self.log = allowed, log
        self.server = socket.create_server(("127.0.0.1", 0))
        self.port = self.server.getsockname()[1]
        threading.Thread(target=self.serve, daemon=True).start()

    def serve(self):
        """Accept connections until the proxy closes."""
        while True:
            try:
                client, _ = self.server.accept()
            except OSError:
                return
            threading.Thread(target=self.handle, args=(client,), daemon=True).start()

    def handle(self, client):
        """Answer one CONNECT request."""
        with client:
            try:
                head = b""
                while b"\r\n\r\n" not in head and len(head) < 65536:
                    part = client.recv(4096)
                    if not part:
                        return
                    head += part
                match = re.match(rb"CONNECT ([\w.-]+):(\d+) ", head)
                host, port = (match.group(1).decode(), int(match.group(2))) if match else ("not a CONNECT", 0)
                allow = host_allowed(host, port, self.allowed)
                with open(self.log, "a") as handle:
                    handle.write("%s %s:%d\n" % ("allow" if allow else "deny", host, port))
                if not allow:
                    client.sendall(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n")
                    return
                client.sendall(b"HTTP/1.1 200 Connection established\r\n\r\n")
                first, name = head.split(b"\r\n\r\n", 1)[1], None
                client.settimeout(30)
                while name is None and len(first) < 65536:
                    name = server_name(first)
                    if name is None:
                        part = client.recv(16384)
                        if not part:
                            return
                        first += part
                if name != host.lower().rstrip("."):
                    with open(self.log, "a") as handle:
                        handle.write("deny %s:%d with the TLS name %r\n" % (host, port, name))
                    return
                client.settimeout(None)
                with socket.create_connection((host, port), timeout=30) as remote:
                    remote.sendall(first)
                    self.copy(client, remote)
            except OSError:
                return

    @staticmethod
    def copy(client, remote):
        """Copy bytes in both directions until one side closes."""
        remote.settimeout(None)
        while True:
            for source in select.select([client, remote], [], [])[0]:
                data = source.recv(65536)
                if not data:
                    return
                (remote if source is client else client).sendall(data)

    def close(self):
        """Stop the proxy."""
        self.server.close()
