title: Three-way matching, explained with one carton of bolts
seo: What is three-way matching in accounts payable?
desc: Order, receipt, bill. If the three agree, pay. If not, ask. What to match, how much difference to allow, and when two documents are enough.
cat: Money
service: process-automation
related: invoice-approval-automation, purchase-order-approval-workflow, duplicate-payments-how-to-stop-them
ask: Paying bills on trust?
date: 2026-12-31
art: loop bill box doc
short: Compare the order, the receipt and the bill line by line before you pay. Allow a small difference with a cap in rupees.
---
You ordered 100 boxes of bolts at ₹240. The storekeeper counted 96. The bill says 100 boxes at ₹255. Nobody lied and nobody was careless, but if you pay that bill as it stands, you lose ₹2,460.

Check the arithmetic. The bill asks for ₹25,500. What you owe is 96 boxes at the agreed ₹240, which is ₹23,040.

::: sum What should you pay on this line?
order | Ordered | 100
got | Received | 96
price | Agreed price, ₹ | 240
billed | Quantity on the bill | 100
bprice | Price on the bill, ₹ | 255
= bill | The bill asks for | billed*bprice | ₹{0}
= owe | You owe | min(order,got)*price | ₹{0}
= diff | Ask about | bill-owe | ₹{0} | nothing, it is below what you owe
:::

Three-way matching is the habit that catches this. Before paying, you compare three records that come from three different people.

::: flow Three records, three people
Order | The buyer says what was agreed and at what price.
Receipt | The store says what actually arrived.
Bill | The supplier says what they want to be paid.
Match | All three agree, so it is released for payment.
Query | One differs, so a person is asked about that line only.
:::

The strength is in the separation. A buyer cannot approve goods that never came, and a storekeeper cannot change a price.

## What to compare

Match line by line, not only on the total. Two errors can cancel each other out and leave a total that looks fine. For each line compare the item, the quantity received and the unit price. Then check the tax and any freight that was not on the order.

## Allow a sensible difference

If you stop every bill for a difference of one rupee, people will learn to click through the warnings. Set a tolerance, meaning a gap small enough to ignore.

A fair starting point is a small percentage with a cap in rupees, whichever is lower. On a ₹5,000 line, 2 per cent is ₹100, and that is fine to let go. On a ₹20 lakh line, 2 per cent is ₹40,000, and that is worth a phone call. The cap is what saves you on big orders.

Quantity needs its own rule. For loose material sold by weight, a small variation is normal. For machines or laptops, the tolerance is zero.

## When two are enough

Not everything has a receipt. Rent, internet and annual software have nothing to count at a gate. For these, match the bill with the contract or the order, and have the person who uses the service confirm it was provided. That is a two-way match.

For small one-off purchases, a match may cost more than the mistake it prevents. Pay them from a card with a limit and review the statement.

## Where it breaks in practice

The weak point is nearly always the receipt. Goods arrive, everyone is busy, and the entry is made three days later from memory. Then the bill arrives first, finds nothing to match with, and waits.

Fix that before buying any software. Give the gate or the store a phone and a very short form: scan the order, enter the count, take a photo. If receiving takes under a minute, it happens on time, and the rest of the match can run by itself.

A system can then do the comparing and send only the odd ones to a person. That leaves your accounts team with the interesting ten bills instead of the boring two hundred. It works alongside [bill approvals without the chasing](b:invoice-approval-automation).
