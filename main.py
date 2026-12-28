"""Synthetic-data learning project: office and events operations dashboard. Not production or employer work. Standard library only."""
from dataclasses import dataclass

@dataclass
class Booking:
    room: str
    start_hour: int
    end_hour: int
    people: int
    capacity: int

def validate(booking):
    if booking.end_hour <= booking.start_hour or booking.people < 0 or booking.capacity <= 0:
        raise ValueError("invalid booking")
    return booking

def clashes(bookings):
    found = []
    for i, first in enumerate(bookings):
        validate(first)
        if first.people > first.capacity:
            found.append({"room": first.room, "issue": "over_capacity"})
        for second in bookings[i + 1:]:
            if first.room == second.room and first.start_hour < second.end_hour and second.start_hour < first.end_hour:
                found.append({"room": first.room, "issue": "overlap"})
    return found

def event_summary(invited, confirmed, attended):
    if min(invited, confirmed, attended) < 0 or confirmed > invited or attended > confirmed:
        raise ValueError("invalid event counts")
    return {"rsvp_rate": round(confirmed / invited, 3) if invited else 0.0,
            "show_rate": round(attended / confirmed, 3) if confirmed else 0.0}

def demo():
    bookings = [Booking("studio", 9, 11, 8, 10), Booking("studio", 10, 12, 6, 10),
                Booking("focus", 9, 10, 5, 4), Booking("arena", 14, 16, 20, 30)]
    return {"issues": clashes(bookings), "event": event_summary(80, 56, 47),
            "rooms_used": sorted({b.room for b in bookings})}

if __name__ == "__main__":
    print(demo())
