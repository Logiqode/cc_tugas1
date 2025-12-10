import http.server
import socketserver
import json

PORT = 8008

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Default to serving index.html
        if self.path == '/':
            self.path = 'index.html'
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

    def do_POST(self):
        # Handle saving
        if self.path == '/save':
            length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(length))
            
            entry = f"{data['expression']} = {data['result']}\n"
            
            # Write to file (This appears in your host folder!)
            with open("history.txt", "a") as f:
                f.write(entry)
                
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Saved")

with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print(f"Serving at port {PORT}")
    httpd.serve_forever()