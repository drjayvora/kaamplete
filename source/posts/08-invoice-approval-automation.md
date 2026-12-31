title: Invoice approvals without the chasing
seo: Invoice approval automation: a practical guide
desc: The bill is on someone's desk. Nobody knows whose. How to design an approval flow that is quick for normal bills and strict with odd ones.
cat: Money
service: process-automation
related: business-process-automation-explained, erp-implementation-checklist, keeping-a-person-in-the-loop
ask: Tired of asking who has the bill?
alt: An invoice passing through a gate, most sheets sliding through and one held aside
short: Let bills that match the order and delivery go straight through, and send only the odd ones to a person with the reason shown.
---
Every accounts team knows the sentence "I sent it to you last week." Somewhere between a supplier's email and a payment there is a bill waiting for a yes, and the only way to find it is to ask around.

The usual fix is a reminder. The better fix is to notice that most bills never needed to wait.

## Treat normal bills and odd bills differently

A bill that matches an order you placed, for goods you received, at the price you agreed, is not a decision. You already made that decision when you placed the order. Accountants call the comparison a three-way match.

::: fork Let the bill choose its own route
Matches the order and the delivery | Goes straight to the books
Small difference, inside your limit | Goes through, with a note
Price or quantity is different | Goes to the buyer
No order exists | Goes to the department head
Same number and supplier seen before | Stops as a likely duplicate
:::

When the routine bills flow through, managers see a handful of real questions instead of a pile of paper. They also read those more carefully. A person asked to approve sixty things will approve sixty things.

## What the flow looks like

::: flow From inbox to paid
Collect | One address for all bills. Nothing goes to personal inboxes.
Read | Supplier, GST number, lines, tax and total are picked out.
Match | Compared with the order, the delivery and past bills.
Ask | Only odd ones, on the phone, with the reason shown.
Book | Entered, filed and scheduled for payment.
:::

Reading is where AI earns its place. Suppliers send bills in every format imaginable, including photos taken on a car bonnet. Older software needed a template for each one. Newer tools cope with the variety, but they do misread, so the total should always be checked against the lines and the tax before anything is booked.

## Why it matters more in India

If your supplier is registered as a micro or small enterprise, the law expects payment within 45 days. After that, interest runs at three times the RBI's bank rate, compounded monthly. A bill that spends three weeks on a desk has used up almost half of that time before anyone looked at it.

So record two dates for every bill, the day it arrived and the day the goods were accepted, and let the system count from there. Your accountant can confirm how the rule applies to each supplier.

## Rules worth writing down

- **Limits by amount.** Decide who can approve how much, and review it once a year.
- **A stand-in for every approver.** Holidays should not stop payments.
- **Nobody approves their own purchase.**
- **Changed bank details always stop the flow.** Someone calls the supplier on a number you already had, not the one in the email. This one habit guards against a very common fraud.

Never automate that last check away.

## Start small

Run the new flow beside the old one for two weeks with your ten most frequent suppliers. Count how many bills go straight through and why the rest stop. If most stop for the same reason, fix the reason. Often it is an order nobody raised, and that is a buying habit rather than an accounts problem.

This kind of flow is what I build under [process automation](s:process-automation).

## Sources
- [Legal framework for MSMEs](https://www.dcmsme.gov.in/publications/LegalFramework.pdf), Office of the Development Commissioner (MSME), for the 45-day limit and interest on late payment.
