
from http.server import HTTPServer, BaseHTTPRequestHandler


class Application(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/health":
            self.send_response(200)
            self.send_header(
                "Content-Type", "application/json"
            )
            self.end_headers()

            self.wfile.write(
                b'{"status": "healthy"}'
            )
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()

        self.wfile.write(b"""
            <html>
                <head>
                    <title>DevSecOps Lab</title>
                </head>
                <body>
                    <h1>DevSecOps Lab - Version 1.0</h1>
                    <p>My first DevSecOps application.</p>
                </body>
            </html>
        """)


HTTPServer(("0.0.0.0", 8080), Application).serve_forever()
