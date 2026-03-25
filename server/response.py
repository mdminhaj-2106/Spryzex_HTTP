from datetime import datetime
from .utils import STATUS_CODES

def formatted_response(res: dict):
    status_code = res.get("status_code", 200)
    reason = STATUS_CODES.get(status_code, "OK")
    content = res.get("content", "")
    content_type = res.get("content_type", "text/plain")
    content_length = res.get("content_length", len(content))
    date = res.get("date", datetime.now()).strftime("%a, %d %b %Y %H:%M:%S GMT")

    # Build response line
    response = f"HTTP/1.1 {status_code} {reason}\r\n"

    # Headers
    response += f"Date: {date}\r\n"
    response += f"Content-Type: {content_type}\r\n"
    response += f"Content-Length: {content_length}\r\n"
    response += "Connection: close\r\n"

    # End headers
    response += "\r\n"

    # Body
    response += content

    return response.encode("utf-8")