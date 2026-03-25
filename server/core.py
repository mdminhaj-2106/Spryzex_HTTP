import socket
from .router import Router
from .request import parser_request
from .response import formatted_response
from .utils import get_data

class Spryzex:
    def __init__(self, host="", port=50009):
        self.host = host
        self.port = port
        self.router = Router()

    def listen(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.host, self.port))
            s.listen(5)

            print(f"Server running on port {self.port}")
            while True:
                conn, addr = s.accept()
                self.handle_connection(conn, addr)

    def handle_connection(self, conn, addr):
        with conn:
            while True:
                try:
                    data = get_data(conn)
                    if not data:
                        break
                    req = parser_request(data)
                    res = self.router.handle(req)

                    response = formatted_response(res)
                    conn.sendall(response)
                except Exception as e:
                    print("Error: ", e)
                    break
    def get(self, path):
        def decorator(func):
            self.router.add_route("GET", path, func)
            return func
        return decorator

    def post(self, path):
        def decorator(func):
            self.router.add_route("POST", path, func)
            return func
        return decorator
