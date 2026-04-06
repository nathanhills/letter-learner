import http.server, os, sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 3001
ROOT = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)
    def log_message(self, fmt, *args):
        print(f"[LetterLearner] {fmt % args}")

with http.server.HTTPServer(("", PORT), Handler) as httpd:
    print(f"[LetterLearner] Serving at http://localhost:{PORT}")
    httpd.serve_forever()
