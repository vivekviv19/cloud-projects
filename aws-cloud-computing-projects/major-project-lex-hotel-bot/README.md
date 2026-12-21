# Major Project: Hotel Booking Chatbot (Amazon Lex V2 + AWS Lambda)

A hotel booking chatbot for **Sunrise Grand Hotel** built with **Amazon Lex V2**. Lex handles the conversation and one small **AWS Lambda** function calculates the price and returns the final booking message.

## Architecture

```
Guest -> Amazon Lex bot (HotelBookingBot)
           |- Welcome   : greets and shows options
           |- RoomInfo  : lists the 4 room types and prices
           `- BookHotel : asks name, room, date, nights, guests -> confirmation
                              |- no  -> cancelled message
                              `- yes -> Lambda (price x nights = total) -> booking message
```

## Rooms

| Category | Price per night (Rs) | Description |
|----------|----------------------|-------------|
| Classic | 2500 | Double bed, AC, up to 2 guests |
| Duplex | 4000 | Two-level room with sitting area, up to 4 guests |
| Deluxe | 5500 | King bed, balcony and city view, up to 3 guests |
| Suite (Royal Suite) | 8000 | Bedroom, lounge and jacuzzi, up to 4 guests |

Keep prices identical in the RoomInfo message and the `ROOMS` dictionary in `lambda_function.py`.

## Files

| File | Purpose |
|------|---------|
| `lambda_function.py` | Fulfilment function: looks up price, computes total and check-out date, returns the booking message |
| `test-event.json` | Sample event for the Lambda Test tab |

## Setup (AWS Console, region us-east-1 or us-west-2)

1. **Lambda**: create `HotelBookingFulfillment` (Python 3.12), paste `lambda_function.py`, Deploy.
2. **Lex**: create a blank bot `HotelBookingBot` (English US).
3. **Slot type** `RoomType` (restrict to values): Classic, Duplex, Deluxe, Suite (synonyms: classic room/standard, duplex room, deluxe room, royal suite/suite room).
4. **Intent Welcome**: utterances `hi`, `hello`, `hey`, `good morning`, `start`. Closing response:
   `Welcome to Sunrise Grand Hotel! I can show you our room types or book a room for you. Say 'show rooms' or 'book a room'.`
5. **Intent RoomInfo**: utterances `show rooms`, `what rooms do you have`, `available rooms`, `room types`, `room prices`, `what are the room categories`. Closing response is the price list from the table above.
6. **Intent BookHotel**: utterances `book a hotel`, `book a room`, `I want to book a room`, `reserve a room`, `I need a hotel room`, `room booking`. Required slots in this order:

   | Slot | Type | Prompt |
   |------|------|--------|
   | GuestName | AMAZON.FirstName | May I have your name for the booking? |
   | RoomType | RoomType | Which room would you like: Classic, Duplex, Deluxe or Suite? |
   | CheckInDate | AMAZON.Date | On which date will you check in? |
   | Nights | AMAZON.Number | How many nights will you stay? |
   | Guests | AMAZON.Number | How many guests will be staying? |

   Confirmation prompt: `{GuestName}, shall I book a {RoomType} room for {Nights} night(s) from {CheckInDate} for {Guests} guest(s)?`
   Declination: `Okay, I have cancelled the booking. Let me know if you need anything else.`
   Fulfilment: enable the Lambda function.
7. **Alias**: open `TestBotAlias` -> English (US) -> attach `HotelBookingFulfillment` (`$LATEST`).
8. **Build**, then **Test**.

## Testing the Lambda alone

In the Lambda Test tab, use `test-event.json`. Expected: Duplex, 3 nights, total **Rs 12000**, check-out `2026-10-23`.

## Sample conversation

```
You : hi
Bot : Welcome to Sunrise Grand Hotel! ...
You : book a room
Bot : May I have your name for the booking?
You : Vivek
Bot : Which room would you like: Classic, Duplex, Deluxe or Suite?
You : duplex
Bot : On which date will you check in?
You : tomorrow
Bot : How many nights will you stay?
You : 3
Bot : How many guests will be staying?
You : 2
Bot : Vivek, shall I book a Duplex room for 3 night(s) from <date> for 2 guest(s)?
You : yes
Bot : Booking confirmed, Vivek! Booking ID: HTL...  Total amount: Rs 12000. ...
```

## Cleanup

Delete the Lex bot, the Lambda function, and optionally the IAM roles starting with `AmazonLex` and `HotelBookingFulfillment-role`.

## Future improvements

Store bookings in DynamoDB, send confirmations via SES/SNS, and host the chat on a web page with the Lex Web UI.

## Screenshots

Add your screenshots to a `screenshots/` folder (Lambda test result, bot overview, slot type, each intent, alias, build success, full test conversation).
