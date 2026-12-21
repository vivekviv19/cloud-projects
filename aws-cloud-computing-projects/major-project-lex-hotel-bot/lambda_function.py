import random
from datetime import date, timedelta

# Room categories and price per night in rupees. Edit freely.
ROOMS = {
    "classic": {"name": "Classic", "price": 2500},
    "duplex": {"name": "Duplex", "price": 4000},
    "deluxe": {"name": "Deluxe", "price": 5500},
    "suite": {"name": "Royal Suite", "price": 8000},
}


def get_slot(slots, name):
    """Return the interpreted value of a slot, or None if it is empty."""
    slot = slots.get(name)
    if slot and slot.get("value"):
        return slot["value"].get("interpretedValue")
    return None


def close(event, state, text):
    """Build the response that tells Lex the conversation step is finished."""
    intent = event["sessionState"]["intent"]
    intent["state"] = state
    return {
        "sessionState": {
            "sessionAttributes": event["sessionState"].get("sessionAttributes", {}),
            "dialogAction": {"type": "Close"},
            "intent": intent,
        },
        "messages": [{"contentType": "PlainText", "content": text}],
    }


def lambda_handler(event, context):
    slots = event["sessionState"]["intent"]["slots"]
    guest = get_slot(slots, "GuestName") or "Guest"
    room_key = (get_slot(slots, "RoomType") or "").strip().lower()
    checkin = get_slot(slots, "CheckInDate")
    guests = get_slot(slots, "Guests") or "1"

    try:
        nights = int(float(get_slot(slots, "Nights")))
    except (TypeError, ValueError):
        nights = 0

    room = ROOMS.get(room_key)
    if room is None or nights < 1:
        return close(
            event,
            "Failed",
            "Sorry, I could not complete the booking. Please say 'book a room' and try again.",
        )

    total = room["price"] * nights
    booking_id = "HTL" + str(random.randint(100000, 999999))

    checkout = ""
    try:
        checkout = (date.fromisoformat(checkin) + timedelta(days=nights)).isoformat()
    except (TypeError, ValueError):
        pass

    message = (
        f"Booking confirmed, {guest}! "
        f"Booking ID: {booking_id}. "
        f"Room: {room['name']} for {guests} guest(s). "
        f"Check-in: {checkin}" + (f", Check-out: {checkout}. " if checkout else ". ") +
        f"Stay: {nights} night(s). "
        f"Price: Rs {room['price']} per night. "
        f"Total amount: Rs {total}. "
        f"Thank you for choosing Sunrise Grand Hotel!"
    )
    return close(event, "Fulfilled", message)
