def success_response(data=None, message="Success"):
    return {
        "success": True,
        "message": message,
        "data": data or {}
    }

def error_response(message="Something went wrong", code="ERROR"):
    return {
        "success": False,
        "message": message,
        "code": code,
        "data": {}
    }