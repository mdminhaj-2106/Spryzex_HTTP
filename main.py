from server.core import Spryzex

app = Spryzex()

@app.get("/")
def home(req):
    return {
        "status_code": 200,
        "content": "Hello World 🚀"
    }

@app.get("/user")
def users(req):
    return {
        "content": "Users list"
    }

app.listen()