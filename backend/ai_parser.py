import re
from datetime import date, timedelta


def mock_parse(description: str):
    text = description.lower()

    # -------------------------
    # Priority
    # -------------------------
    if "urgent" in text or "asap" in text:
        priority = "high"
    elif "whenever" in text or "low priority" in text:
        priority = "low"
    else:
        priority = "medium"

    # -------------------------
    # Due date
    # -------------------------
    due_date = None
    due_date_text = None

    today = date.today()

    if "today" in text:
        due_date = today
        due_date_text = "today"

    elif "tomorrow" in text:
        due_date = today + timedelta(days=1)
        due_date_text = "tomorrow"

    elif "next week" in text:
        due_date = today + timedelta(days=7)
        due_date_text = "next week"

    else:
        weekdays = {
            "monday": 0,
            "tuesday": 1,
            "wednesday": 2,
            "thursday": 3,
            "friday": 4,
            "saturday": 5,
            "sunday": 6
        }

        for day_name, day_number in weekdays.items():

            if f"next {day_name}" in text:
                days_ahead = (day_number - today.weekday()) % 7

                if days_ahead == 0:
                    days_ahead = 7

                due_date = today + timedelta(days=days_ahead)
                due_date_text = f"next {day_name}"
                break

    # -------------------------
    # Title
    # -------------------------
    title = description

    for word in ["urgent", "asap", "whenever", "low priority"]:
        title = re.sub(
            rf"\b{re.escape(word)}\b",
            "",
            title,
            flags=re.IGNORECASE
        )

    if due_date_text:
        title = re.sub(
            rf"\b{re.escape(due_date_text)}\b",
            "",
            title,
            flags=re.IGNORECASE
        )

    title = re.sub(r"\s+", " ", title).strip()

    if not title:
        title = "Untitled task"

    return {
        "title": title,
        "priority": priority,
        "due_date": due_date.isoformat() if due_date else None
    }