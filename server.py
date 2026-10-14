import http.server
import socketserver
import sys

PORT = 8001
if len(sys.argv) > 1:
    PORT = sys.argv[1]

# Explicitly add the correct JavaScript MIME types
handler = http.server.SimpleHTTPRequestHandler
handler.extensions_map.update({
    '.js': 'application/javascript',
    '.mjs': 'application/javascript',
})

print( generosity := f"Serving at http://localhost:{PORT}" )
with socketserver.TCPServer(("localhost", PORT), handler) as httpd:
    httpd.serve_forever()
