from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from os import environ


class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return

        body = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hola mundo</title>
</head>
<body>
  <main><h1>¡Hola mundo!</h1></main>
</body>
</html>
""".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(environ.get("PORT", "8080"))
    with ThreadingHTTPServer(("0.0.0.0", port), HelloHandler) as server:
        server.serve_forever()
