from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class SimpleHTTPHandler(BaseHTTPRequestHandler):
    
    def do_GET(self):
        """处理GET请求"""
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b'<h1>Welcome to Simple HTTP Server</h1>')
        
        elif self.path == '/api/data':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            data = {
                "name": "Server Data",
                "version": "1.0",
                "items": [1, 2, 3, 4, 5]
            }
            self.wfile.write(json.dumps(data).encode())
    
    def do_POST(self):
        """处理POST请求"""
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data.decode())
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {
                "status": "success",
                "received": data
            }
            self.wfile.write(json.dumps(response).encode())
        except:
            self.send_response(400)
            self.end_headers()

def run_server(port=8000):
    """启动HTTP服务器"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPHandler)
    print(f"Server running on port {port}")
    httpd.serve_forever()

# 注释掉实际运行，展示代码结构
# if __name__ == '__main__':
#     run_server()