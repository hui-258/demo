#!/usr/bin/env python3
"""Serve the static demo locally; Python 3.9+, no dependencies."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading
import webbrowser

parser = argparse.ArgumentParser(description="Start GLOBELINGO Demo")
parser.add_argument("--port", type=int, default=4173)
parser.add_argument("--no-browser", action="store_true")
args = parser.parse_args()
site = Path(__file__).resolve().parent / "site"
handler = partial(SimpleHTTPRequestHandler, directory=str(site))
try:
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
except OSError as error:
    parser.exit(1, f"Cannot start demo: {error}. Try --port 4174.\n")
url = f"http://127.0.0.1:{server.server_port}/"
print(f"GLOBELINGO Demo: {url} — Ctrl+C to stop", flush=True)
if not args.no_browser:
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    server.server_close()
