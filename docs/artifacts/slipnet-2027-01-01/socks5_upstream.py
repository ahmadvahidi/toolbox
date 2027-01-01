"""Minimal SOCKS5 (no-auth, CONNECT only) server used as dnstt-server upstream.
Listens on 127.0.0.1:1080 and relays CONNECT requests to the internet."""
import socket, struct, threading, sys

HOST, PORT = "127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 1080


def relay(a, b):
    try:
        while True:
            d = a.recv(65536)
            if not d:
                break
            b.sendall(d)
    except OSError:
        pass
    finally:
        for s in (a, b):
            try:
                s.close()
            except OSError:
                pass


def handle(c):
    try:
        n = c.recv(2)[1]
        c.recv(n)                       # methods
        c.sendall(b"\x05\x00")          # no auth
        ver, cmd, _, atyp = c.recv(4)
        if atyp == 1:
            host = socket.inet_ntoa(c.recv(4))
        elif atyp == 3:
            host = c.recv(c.recv(1)[0]).decode()
        else:
            host = socket.inet_ntop(socket.AF_INET6, c.recv(16))
        port = struct.unpack(">H", c.recv(2))[0]
        r = socket.create_connection((host, port), timeout=15)
        c.sendall(b"\x05\x00\x00\x01" + socket.inet_aton("0.0.0.0") + b"\x00\x00")
        threading.Thread(target=relay, args=(c, r), daemon=True).start()
        relay(r, c)
    except Exception as e:
        print("socks err:", e, flush=True)
        try:
            c.close()
        except OSError:
            pass


s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((HOST, PORT))
s.listen(64)
print(f"upstream socks5 on {HOST}:{PORT}", flush=True)
while True:
    conn, _ = s.accept()
    threading.Thread(target=handle, args=(conn,), daemon=True).start()
