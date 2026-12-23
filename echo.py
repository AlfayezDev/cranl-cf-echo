import json, os, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class H(BaseHTTPRequestHandler):
    def _respond(self):
        n = int(self.headers.get('content-length', 0) or 0)
        body = self.rfile.read(n).decode('utf-8', 'replace') if n else ''
        data = {"path": self.path, "method": self.command, "headers": dict(self.headers), "body": body, "client": self.client_address[0], "server_time": time.time()}
        out = json.dumps(data).encode()
        self.send_response(200)
        self.send_header('content-type', 'application/json')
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
