#!/usr/bin/env python3
"""NET - server statico con supporto HTTP Range.

Il Range serve il seeking del video: senza, il browser non puo' saltare a un
frame e l'anteprima step by step non funziona.
"""
import os, re, sys, urllib.parse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, *a):
        pass

    def _copy(self, f, length):
        try:
            while length > 0:
                chunk = f.read(min(65536, length))
                if not chunk:
                    break
                self.wfile.write(chunk)
                length -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_POST(self):
        """POST /_save?name=x.jpg  -- salva un fotogramma (solo uso locale)."""
        if not self.path.startswith("/_save"):
            self.send_error(404)
            return
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        name = os.path.basename(q.get("name", ["frame.jpg"])[0])
        if not name.endswith((".jpg", ".jpeg", ".png")):
            self.send_error(400)
            return
        out = os.path.join(ROOT, "stills")
        os.makedirs(out, exist_ok=True)
        n = int(self.headers.get("Content-Length", 0))
        with open(os.path.join(out, name), "wb") as f:
            f.write(self.rfile.read(n))
        self.send_response(200)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"ok")

    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            return super().send_head()
        try:
            f = open(path, "rb")
        except OSError:
            self.send_error(404)
            return None
        size = os.fstat(f.fileno()).st_size
        mime = self.guess_type(path)
        rng = self.headers.get("Range")
        if rng:
            m = re.match(r"bytes=(\d*)-(\d*)", rng)
            if m:
                start = int(m.group(1)) if m.group(1) else 0
                end = int(m.group(2)) if m.group(2) else size - 1
                end = min(end, size - 1)
                if start > end:
                    self.send_error(416)
                    f.close()
                    return None
                length = end - start + 1
                self.send_response(206)
                self.send_header("Content-Type", mime)
                self.send_header("Accept-Ranges", "bytes")
                self.send_header("Content-Range", "bytes %d-%d/%d" % (start, end, size))
                self.send_header("Content-Length", str(length))
                self.end_headers()
                f.seek(start)
                self._copy(f, length)
                f.close()
                return None
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(size))
        self.end_headers()
        self._copy(f, size)
        f.close()
        return None


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8732
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print("NET: http://127.0.0.1:%d/NET.html" % port, flush=True)
    srv.serve_forever()
