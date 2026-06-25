def calculator(expression: str):
    try:
        return str(eval(expression))
    except:
        return "Invalid expression"


def weather(city: str):
    # fake demo tool (replace with API later)
    return f"Weather in {city}: 32°C, Sunny"


def get_user_info():
    return {
        "name": "Gokul User",
        "plan": "Free",
        "status": "active"
    }