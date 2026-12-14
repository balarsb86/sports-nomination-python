EVENTS = ["cricket", "football", "badminton", "athletics"]


def validate_name(name):
    if not isinstance(name, str):
        return False
    cleaned = name.strip()
    if len(cleaned) < 2:
        return False
    return all(ch.isalpha() or ch == " " for ch in cleaned)


def validate_event(event):
    if not isinstance(event, str):
        return False
    return event.strip().lower() in EVENTS


def get_category(age):
    if not isinstance(age, int):
        return None
    if 10 <= age <= 17:
        return "junior"
    if 18 <= age <= 35:
        return "senior"
    if 36 <= age <= 60:
        return "veteran"
    return None
