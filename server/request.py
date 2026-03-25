def parser_request(res: str) -> dict:
    lines = res.split("\r\n")

    # Guard: empty or malformed request
    if not lines or len(lines[0].split(" ")) < 3:
        raise ValueError("Malformed Request Line")

    try:
        method, path, version = lines[0].split(" ")
    except ValueError:
        raise ValueError("Invalid Request Line")

    headers = {}
    for line in lines[1:]:
        if line == "":
            break
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        headers[key.strip()] = value.strip()

    return {
        "method": method,
        "path": path,
        "version": version,
        "headers": headers
    }