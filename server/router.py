class Router:
    def __init__(self):
        self.routes = {}

    def add_route(self, method, path, handler):
        self.routes[(method, path)] = handler
    
    def handle(self, req):
        method = req["method"]
        path = req["path"]

        handler = self.routes.get((method, path))

        if not handler:
            return {
                "status_code": 404,
                "content": "Not Found"
            }
        return handler(req)