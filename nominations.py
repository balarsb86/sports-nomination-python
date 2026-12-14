from eligibility import validate_name, validate_event, get_category

MAX_PER_EVENT = 3


class NominationBoard:
    def __init__(self):
        self.nominations = []
        self.next_id = 1

    def nominate(self, name, age, event):
        if not validate_name(name):
            raise ValueError("Invalid name")
        if not validate_event(event):
            raise ValueError("Unknown event")
        category = get_category(age)
        if category is None:
            raise ValueError("Age must be between 10 and 60")

        name = name.strip()
        event = event.strip().lower()
        if self.is_nominated(name, event):
            raise ValueError("Already nominated for this event")
        if self.is_full(event):
            raise ValueError("Event is full")

        nomination = {
            "id": self.next_id,
            "name": name,
            "age": age,
            "event": event,
            "category": category,
        }
        self.nominations.append(nomination)
        self.next_id += 1
        return nomination

    def is_nominated(self, name, event):
        for n in self.nominations:
            same_name = n["name"].lower() == name.strip().lower()
            if same_name and n["event"] == event.strip().lower():
                return True
        return False

    def is_full(self, event):
        return len(self.list_by_event(event)) >= MAX_PER_EVENT

    def list_by_event(self, event):
        wanted = event.strip().lower()
        return [n for n in self.nominations if n["event"] == wanted]

    def withdraw(self, nomination_id):
        for n in self.nominations:
            if n["id"] == nomination_id:
                self.nominations.remove(n)
                return True
        return False

    def count_by_category(self):
        counts = {"junior": 0, "senior": 0, "veteran": 0}
        for n in self.nominations:
            counts[n["category"]] += 1
        return counts
