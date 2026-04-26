import http.server, os, sys
os.chdir(os.path.join(os.path.dirname(__file__), "frontend"))
http.server.HTTPServer(("", 3000), http.server.SimpleHTTPRequestHandler).serve_forever()
