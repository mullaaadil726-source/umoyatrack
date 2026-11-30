# User Guide: UmoyaTrack v1.1.0

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Saturday 21 November 2026 (Day 10) |

## Everyone: logging in and out

1. Open the UmoyaTrack address in your browser.
2. Type your username and password and press **Log in**. After 5 wrong passwords the account is locked for 15 minutes; ask the admin to unlock it by resetting the password.
3. Press **Log out** when you are done. You are logged out automatically after 30 minutes of no use.

## Clerk: capture a waybill

1. Choose **Capture waybill**.
2. Choose the customer. Fill in the recipient's name, phone, address and the destination town.
3. Choose the zone (Local = within eThekwini, Regional = rest of KwaZulu-Natal, National = outside KwaZulu-Natal) and the service (Economy or Express).
4. Enter the weight in kg (30 kg at most) and the size in cm (length, width, height).
5. Press **Calculate fee** and tell the customer the fee.
6. Press **Save waybill**. Give the customer the waybill number. You can print a confirmation.
7. If a red message appears, read it, correct the field it points to and try again.

## Clerk and Admin: find a waybill and assign a driver

1. Choose **Waybills**, type part of the number, or choose a customer, a status or a month, and press **Search**.
2. Click the waybill number to see the details and the history.
3. Choose a driver and press **Save driver**. Parcels with a final status (Delivered or Returned to sender) cannot be changed.

## Driver: update a parcel (phone)

1. Log in. You see only your parcels.
2. Tap a parcel. You see the name, address and a phone number you can tap to call.
3. Tap the button for what happened: **Collected**, **In transit**, **Out for delivery**, **Delivered** or **Delivery failed**. Only the allowed buttons are shown.
4. After a first failed attempt, tap **Out for delivery** again when you try a second time. After a second failed attempt the parcel is returned to the sender automatically.

## Customer: track a parcel

1. Open the tracking page (no login).
2. Type the waybill number, for example UMY-000001, and press **Track**.
3. You see the status and the history. "Not found" means the number is wrong or does not exist.

## Admin

- **Status summary:** choose a date and see the parcels in each status; **Download CSV** saves the table.
- **Revenue:** choose a month (for example 2026-11) to see revenue per customer and the total; **Download CSV**.
- **Users:** add a user (drivers must be linked to a driver record), reset a password, deactivate or activate a user.
- **Customers:** add a customer or edit the details.

## Help

| Problem | What to do |
|---|---|
| Forgot password | Ask an admin to reset it |
| "Parcels over 30 kg are not accepted" | The parcel is too heavy for the service |
| A fee looks wrong | Check the weight and the size; if still wrong, tell the Operations Manager with the waybill number |
| The page says "form expired" | Go back, reload the page and try again |
