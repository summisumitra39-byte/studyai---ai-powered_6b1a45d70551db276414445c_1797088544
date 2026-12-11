def validate_required_fields(data, required_fields):
    if not isinstance(data, dict):
        return "Invalid request body"
    for field in required_fields:
        if field not in data or data[field] in [None, "", []]:
            return f"{field} is required"
    return None

def validate_string(value, field_name, min_len=1):
    if not isinstance(value, str) or len(value.strip()) < min_len:
        return f"{field_name} must be a valid string"
    return None