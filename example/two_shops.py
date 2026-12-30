import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import ProxyHandler, Request, build_opener

REQUESTS_PER_SHOP = 50
TOKENS = {"mugs": "token-of-mugs", "posters": "token-of-posters"}

received = []


class PretendEtsy(BaseHTTPRequestHandler):

    def do_GET(self):
        received.append((self.headers["Authorization"], self.headers["Via"], self.path))
        self.send_response(200)
        self.end_headers()

    def log_message(self, *arguments):
        pass


class PretendProxy(BaseHTTPRequestHandler):

    def do_GET(self):
        headers = {"Authorization": self.headers["Authorization"], "Via": self.server.label}
        with build_opener(ProxyHandler({})).open(Request(self.path, headers=headers), timeout=5) as answer:
            self.send_response(answer.status)
        self.end_headers()

    def log_message(self, *arguments):
        pass


def start(handler, label=None):
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.label = label
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def address_of(server):
    return f"http://127.0.0.1:{server.server_port}"


def visit(etsy, shop, proxy):
    opener = build_opener(ProxyHandler({"http": address_of(proxy)}))
    request = Request(f"{address_of(etsy)}/{shop}", headers={"Authorization": TOKENS[shop]})
    for _ in range(REQUESTS_PER_SHOP):
        opener.open(request, timeout=5).close()


def count_crossings():
    crossings = 0
    for token, proxy, path in received:
        shop = path.rsplit("/", 1)[1]
        if token != f"token-of-{shop}" or proxy != f"proxy-of-{shop}":
            crossings += 1
    return crossings


def main():
    for name in ("NO_PROXY", "no_proxy"):
        os.environ.pop(name, None)
    if "--swap-tokens" in sys.argv:
        TOKENS["mugs"], TOKENS["posters"] = TOKENS["posters"], TOKENS["mugs"]
    etsy = start(PretendEtsy)
    mugs = start(PretendProxy, "proxy-of-mugs")
    posters = start(PretendProxy, "proxy-of-posters")
    if "--share-one-proxy" in sys.argv:
        posters = mugs
    shops = [threading.Thread(target=visit, args=(etsy, "mugs", mugs)),
             threading.Thread(target=visit, args=(etsy, "posters", posters))]
    for shop in shops:
        shop.start()
    for shop in shops:
        shop.join()
    crossings = count_crossings()
    print(f"{len(received)} requests received, {crossings} crossings")
    return 1 if crossings or len(received) != 2 * REQUESTS_PER_SHOP else 0


if __name__ == "__main__":
    sys.exit(main())
