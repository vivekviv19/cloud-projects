# AWS Cloud Computing Minor & Major Projects

This repository documents an AWS Cloud Computing project consisting of two parts:

- **Minor project:** A public College Admission Form hosted as a static website on Amazon S3.
- **Major project:** A hotel booking chatbot built with Amazon Lex V2 and AWS Lambda.

## Project Overview

| Project | Main AWS services | Final output |
| --- | --- | --- |
| Minor | Amazon S3 | Public static website URL |
| Major | Amazon Lex V2, AWS Lambda, IAM | Working hotel booking conversation in the Lex test window |

Both projects can be completed using the AWS web console. No software installation is required in the AWS console.

## Minor Project: College Admission Website

### Aim

Host a College Admission Form on Amazon S3 and serve it as a public static website.

### Features

The form collects:

- Full name
- Date of birth
- Gender
- Email address
- 10-digit mobile number
- 12th percentage
- Course applied for
- Address

After submission, JavaScript in the browser displays:

- Application number
- Applicant name
- Selected course
- 12th percentage
- Confirmation email address

No server or database is used for the minor project.

### AWS Architecture

```text
Web browser
    |
    | HTTP request
    v
S3 static website endpoint
    |
    +--> index.html
    +--> error.html
```

Amazon S3 serves the HTML files directly. Public read access is enabled using the bucket policy and by disabling Block Public Access.

### AWS Setup

1. Create an S3 general-purpose bucket in any AWS region.
2. Disable **Block all public access** for the bucket and acknowledge the warning.
3. Upload `index.html` and `error.html` to the bucket.
4. Enable **Static website hosting**.
5. Set `index.html` as the index document and `error.html` as the error document.
6. Add a bucket policy that allows public `s3:GetObject` access.
7. Open the S3 website endpoint and test the form and 404 page.

### Example Bucket Policy

Replace `your-bucket-name` with the actual bucket name:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadForWebsite",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": [
        "arn:aws:s3:::your-bucket-name/*",
        "arn:aws:s3:::your-bucket-name"
      ]
    }
  ]
}
```

### Minor Project Files

- `index.html` - Admission form and browser-side validation
- `error.html` - Custom 404 page

The college name, courses, and colors can be customized in `index.html`.

### Expected Output

The website displays an admission form and a green confirmation summary after submission. Adding an invalid path to the S3 website endpoint, such as `/abc`, displays the custom error page.

## Major Project: Hotel Booking Chatbot

### Aim

Build a conversational hotel booking bot that welcomes guests, lists room categories and prices, collects booking details, asks for confirmation, and returns a calculated booking summary.

### AWS Services

- Amazon Lex V2
- AWS Lambda
- AWS Identity and Access Management (IAM)
- Amazon CloudWatch Logs

Use US East (N. Virginia) `us-east-1` or US West (Oregon) `us-west-2` for both Lex and Lambda.

### Bot Architecture

```text
Guest
  |
  | Text conversation
  v
Amazon Lex V2 Bot
  |
  +--> Welcome intent
  +--> RoomInfo intent
  +--> BookHotel intent
                 |
                 | Fulfillment after confirmation
                 v
        AWS Lambda function
                |
                +--> Room price lookup
                +--> Total calculation
                +--> Checkout date calculation
                +--> Booking confirmation response
```

### Intents

| Intent | Purpose |
| --- | --- |
| Welcome | Greets the guest and explains available actions |
| RoomInfo | Displays room categories, descriptions, and nightly prices |
| BookHotel | Collects and confirms room booking information |

### Room Categories

| Category | Price per night | Description |
| --- | ---: | --- |
| Classic | Rs 2,500 | Double bed, AC, up to 2 guests |
| Duplex | Rs 4,000 | Two-level room with sitting area, up to 4 guests |
| Deluxe | Rs 5,500 | King bed, balcony and city view, up to 3 guests |
| Suite (Royal Suite) | Rs 8,000 | Bedroom, lounge and jacuzzi, up to 4 guests |

Keep these prices consistent in the RoomInfo response and the Lambda function.

### Booking Slots

| Slot | Slot type | Prompt |
| --- | --- | --- |
| GuestName | AMAZON.FirstName | May I have your name for the booking? |
| RoomType | Custom `RoomType` slot type | Which room would you like: Classic, Duplex, Deluxe or Suite? |
| CheckInDate | AMAZON.Date | On which date will you check in? |
| Nights | AMAZON.Number | How many nights will you stay? |
| Guests | AMAZON.Number | How many guests will be staying? |

### Lambda Fulfillment

Create an AWS Lambda Python function named `HotelBookingFulfillment`.

The function:

- Reads the five Lex slot values.
- Looks up the selected room in a price dictionary.
- Calculates the total by multiplying the nightly price by the number of nights.
- Calculates the checkout date.
- Generates a booking ID.
- Returns a fulfillment message to Lex.

### Lambda Room Price Data

```python
ROOMS = {
    "classic": {"name": "Classic", "price": 2500},
    "duplex": {"name": "Duplex", "price": 4000},
    "deluxe": {"name": "Deluxe", "price": 5500},
    "suite": {"name": "Royal Suite", "price": 8000},
}
```

For a Duplex room with 3 nights and 2 guests, the expected total is Rs 12,000.

### Example Test Conversation

```text
You: hi
Bot: Welcome to Sunrise Grand Hotel!

You: show rooms
Bot: Lists Classic, Duplex, Deluxe, and Suite with prices.

You: book a room
Bot: May I have your name for the booking?

You: Vivek
Bot: Which room would you like: Classic, Duplex, Deluxe or Suite?

You: duplex
Bot: On which date will you check in?

You: 3 nights later
Bot: How many nights will you stay?

You: 3
Bot: How many guests will be staying?

You: 2
Bot: Vivek, shall I book a Duplex room for 3 night(s) from the selected date for 2 guest(s)?

You: yes
Bot: Booking confirmed with a booking ID, room, dates, nightly price, and total amount.
```

Also test:

- Saying **no** at confirmation to verify the cancellation response.
- Entering an invalid room name such as `penthouse` to verify that Lex asks for the room again.

## Major Project Build Steps

1. Create the Lambda function and deploy the fulfillment code.
2. Test the Lambda function with a sample Lex event.
3. Create a blank Lex bot named `HotelBookingBot`.
4. Create the custom `RoomType` slot type with Classic, Duplex, Deluxe, and Suite values.
5. Create the Welcome, RoomInfo, and BookHotel intents.
6. Configure all required BookHotel slots.
7. Enable confirmation and Lambda fulfillment.
8. Attach `HotelBookingFulfillment` to `TestBotAlias`.
9. Build the bot and test the complete conversation in the Lex test window.

## Demonstration Screenshots

### Minor Project

1. S3 Create bucket page
2. Block Public Access settings
3. Uploaded `index.html` and `error.html`
4. Static website hosting settings
5. Saved bucket policy
6. Public website in a browser
7. Filled admission form and confirmation summary
8. Custom error page

### Major Project

1. Deployed Lambda code and successful test
2. Lex bot overview
3. Custom `RoomType` slot type
4. Welcome, RoomInfo, and BookHotel intents
5. Test alias with Lambda attached
6. Successful bot build
7. Full Lex conversation through booking confirmation

## Cleanup

After the demonstration:

1. Empty and delete the S3 bucket.
2. Delete the Lex bot.
3. Delete the Lambda function.
4. Delete unused Lex and Lambda IAM roles when appropriate.

AWS usage in these demonstrations should remain within small development limits, but AWS pricing and free-tier terms can change. Monitor billing and remove resources after evaluation.

## Viva Summary

- **S3 static website hosting** serves HTML, CSS, JavaScript, and images without server code.
- **Block Public Access** must be disabled where the bucket policy explicitly permits public reads.
- **Bucket policy** grants principals permission to perform `s3:GetObject` on bucket objects.
- **Error document** controls the page displayed for missing S3 objects or invalid paths.
- **Amazon Lex** creates conversational interfaces using intents and slot values.
- **Intent** represents a user's goal.
- **Utterance** is a phrase that triggers an intent.
- **Slot** is information that Lex collects from the user.
- **Lambda** provides custom price, date, and total calculation logic.
- **Bot alias** points to a bot version and stores deployment settings such as Lambda integration.
