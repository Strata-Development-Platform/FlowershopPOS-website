"""Development-only static preview; production serves dist directly."""
from argparse import ArgumentParser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
p = ArgumentParser()
p.add_argument('--host', default='127.0.0.1')
p.add_argument('--port', type=int, default=4173)
p.add_argument('--strictPort', action='store_true')
args = p.parse_args()
root = Path(__file__).resolve().parents[1] / 'dist'
server = ThreadingHTTPServer((args.host, args.port), partial(SimpleHTTPRequestHandler, directory=str(root)))
server.serve_forever()
