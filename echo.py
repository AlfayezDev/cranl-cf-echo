import json, os, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class H(BaseHTTPRequestHandler):
    def _respond(self):
        n = int(self.headers.get('content-length', 0) or 0)
        body = self.rfile.read(n).decode('utf-8', 'replace') if n else ''
        path = self.path.split('?')[0]
        data = {"path": self.path, "method": self.command, "headers": dict(self.headers), "body": body, "client": self.client_address[0], "server_time": time.time()}
        out = json.dumps(data).encode()
        self.send_response(200)
        self.send_header('content-type', 'application/json')
        if path == '/cached' and self.command in ('GET', 'HEAD'):
            self.send_header('cache-control', 'public, max-age=30')
        elif path == '/smax' and self.command in ('GET', 'HEAD'):
            self.send_header('cache-control', 'public, s-maxage=60, max-age=0')
        elif path == '/cdncache' and self.command in ('GET', 'HEAD'):
            self.send_header('cdn-cache-control', 'max-age=60')
        elif self.command in ('GET', 'HEAD'):
            self.send_header('cache-control', 'no-store')
        else:
            self.send_header('cache-control', 'no-store')
        self.send_header('content-length', str(len(out)))
        self.end_headers()
        self.wfile.write(out)
    do_GET = _respond
    do_POST = _respond
    do_PUT = _respond
    do_DELETE = _respond
    def log_message(self, *a):
        pass

port = int(os.environ.get('PORT', '8080'))
ThreadingHTTPServer(('0.0.0.0', port), H).serve_forever()
