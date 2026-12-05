from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class APIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ["/", "/api"]:
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            data = {
                "nombre": "Josue Daniel Lopez Carias",
                "album_favorito": "Lil Fantasy Vol. 1"
            }
            self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    print("Servidor corriendo en http://localhost:8000")
    HTTPServer(("0.0.0.0", 8000), APIHandler).serve_forever()
