title: How the same bill gets paid twice, and how to stop it
seo: How to prevent duplicate supplier payments
desc: Double payments rarely look like doubles. The five ways they slip through and the checks that catch them before the money leaves.
cat: Money
service: process-automation
related: three-way-matching-explained, bank-reconciliation-automation, vendor-onboarding-checklist
ask: Not sure if you have paid a bill twice?
date: 2026-12-31
art: split bill bill
short: Look for the same amount and supplier, not only the same bill number. Then give all bills one front door and each supplier one record.
---
Nobody decides to pay a supplier twice. It happens because the second bill does not look like the first.

A supplier emails an invoice. A week later, having heard nothing, they send it again with "reminder" in the subject. The first copy was entered as INV-0457. The second is entered by a colleague as 457. To the software, those are two different bills.

## Five ways it slips through

- **The number was typed differently.** Extra zeros, a missing dash, a letter O in place of a zero.
- **The supplier exists twice.** One record says "Shree Traders" and another says "Shri Traders Pvt Ltd". A duplicate check inside each record finds nothing.
- **Two routes in.** One copy came by email to accounts and another by hand to the site office.
- **Two ways to pay.** An employee paid by card and claimed it as an expense, while the bill was also paid by bank transfer.
- **An advance was forgotten.** Half was paid at the time of order, and then the full bill was cleared.

## Checks that work

The usual software check looks for the same supplier and the same bill number. As the list above shows, that misses most real cases. Add wider ones.

::: fork Look for this, then do that
Same amount, same supplier, within 60 days | Hold and compare the two bills side by side
Numbers match after removing zeros, dashes and letters | Hold as a likely duplicate
Same bank account on two supplier records | Merge the records before paying either
Open advance against this supplier | Show it to whoever releases the payment
:::

Expect false alarms. A monthly rent bill has the same amount every time. Let people mark such suppliers as regular so that the check stays useful.

## Fix the way bills arrive

Checks catch the problem late. The better cure is one front door. Create a single address for bills, tell every supplier to use it, and politely refuse other routes. When a supplier can also [see the status of their bill](b:vendor-portal-for-suppliers), they have no reason to send it again.

Then clean the supplier list. Choose one field that cannot vary, such as the GSTIN, and do not allow two active records with the same one. Large suppliers with several state registrations will need a parent record, so plan for that.

## Look back once

It is worth searching the past. Export two years of payments, sort by supplier and amount, and look for pairs that are close together. This takes an afternoon in a spreadsheet. Suppliers normally show a double payment as a credit in their statement, so asking your largest suppliers for a statement of account is the quickest test of all.

If you find something, do not start with blame. Ask which of the five doors it came through, and close that door. A firm that finds one duplicate and changes nothing will usually find another.
