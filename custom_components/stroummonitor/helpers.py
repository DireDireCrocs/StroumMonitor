"""Helper functions for StroumMonitor."""

from homeassistant.util.dt import now

SLOTS = [f"{h:02d}00" for h in range(1, 25)]
T_KEYS = [f"t{s}" for s in SLOTS]
P_KEYS = [f"p{s}" for s in SLOTS]


def get_day(data: dict, index: int) -> dict:
    """Return the timetable dict for a given day index."""
    return data["entities"][index]["rel"][0]


def get_worst_level(day):
    values = [int(day[k]) for k in T_KEYS]
    return max(values)


def find_next_peak_end(data):
    start = find_next_peak(data)
    if not start:
        return None

    date, _ = start.split("T")
    year, month, day = map(int, date.split("-"))

    for day_index in range(0, 3):
        day = get_day(data, day_index)
        if day["date"] != date:
            continue

        # find start slot hour offset
        for h in range(1, 25):
            slot = f"p{h:02d}00"
            if day[slot] == "1":
                # go forward until 0
                end = h
                while end <= 24 and day[f"p{end:02d}00"] == "1":
                    end += 1
                return f"{date}T{end-1:02d}:00"

    return None

def find_next_peak(data):
    current = now().astimezone()
    hour_now = current.hour + 1

    for day_index in range(3):
        day = get_day(data, day_index)

        start_slot = 1 if day_index else hour_now

        for h in range(start_slot, 25):
            slot = f"p{h:02d}00"
            if day[slot] == "1":
                date = day["date"]
                return f"{date}T{h-1:02d}:00"  # slot refers to interval
    return None


def find_next_red(data):
    for day_index in range(3):
        day = get_day(data, day_index)
        for h in range(1, 25):
            if day[f"t{h:02d}00"] == "2":
                return f"{day['date']}T{h-1:02d}:00"
    return None
