"""Date and time reporting."""
from datetime import datetime


def get_current_time():
    """Return the time, for example 3:45 PM."""
    return datetime.now().strftime("%I:%M %p").lstrip("0")


def get_current_date():
    """Return the date, for example Friday, 15 January 2027."""
    return datetime.now().strftime("%A, %d %B %Y")
