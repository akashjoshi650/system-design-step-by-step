# Serves this folder on http://localhost:8081 with caching turned off,
# so the browser always gets the newest index.html and sw.js.
import http.server, os, socketserver, webbrowser

PORT = 8081
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class NoCache(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      '.webmanifest': 'application/manifest+json', '.js': 'text/javascript'}
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    allow_reuse_address = True

with Server(('localhost', PORT), NoCache) as httpd:
    print(f'System Design Atlas running at http://localhost:{PORT}  (close this window to stop)')
    webbrowser.open(f'http://localhost:{PORT}')
    httpd.serve_forever()
