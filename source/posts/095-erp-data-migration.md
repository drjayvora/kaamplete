title: Opening balances and old habits: moving data into a new ERP
seo: ERP data migration: a step-by-step plan
desc: Which data to bring, in what order, how to prove it is right, and why a go-live at year end is not always the best idea.
cat: Systems
service: erp
related: master-data-cleaning, user-acceptance-testing, erp-implementation-checklist
ask: Nervous about the switch?
date: 2026-12-31
art: flow db list flag
short: Bring clean lists and everything still open, not years of finished transactions. Prove four totals to the last rupee.
---
On the night before a new system goes live, someone always asks, "Shall we bring all the old transactions too?" It sounds safe. It is usually the most expensive sentence in the project.

## Three kinds of data

**Lists.** Customers, suppliers, items, prices, staff. These you need, and they must be clean.

**Open things.** Unpaid bills, orders not delivered, stock on the shelf, bank balances. You need every one of these, exactly as they stand on the day of the switch.

**History.** Everything that is finished. You need to be able to look at it. You seldom need it inside the new system.

::: compare What to do with the past
Tempting | Better
Load seven years of bills | Keep the old system readable for looking things up
Load every movement of stock | Load the count on the day
Every payment ever made | The balance per customer, bill by bill
One figure for "owed by customers" | The list of open bills that makes up the figure
:::

That last line is important. If you load a single total, you cannot match next week's payments to a bill.

## The order matters

An open bill needs a customer. An item needs a unit. A stock count needs an item and a warehouse. So load the foundations first: units, tax rates, accounts, warehouses. Then items, customers and suppliers. Then prices. Then the open bills, orders, stock and balances. If something fails, fix it at its own level before going on.

## Prove it

Do not "have a look". Compare totals. Four numbers should match between the old system and the new one to the last rupee: what customers owe, what you owe suppliers, the value of the stock, and the bank. If you are using full accounts, the trial balance should match line by line.

Then take samples. Ten customers, ten items, five open orders, chosen by the people who know them. Get the head of accounts to sign the comparison. Not for ceremony, but because signing makes people look.

## Choosing the day

::: matrix When to switch
Start of the financial year | Clean books, but accounts is at its busiest.
Start of a quarter | A fair compromise for most. | best
Start of a month | Fine for stock and orders. More work for tax.
Middle of a month | Only if you must.
:::

Whatever you choose, count the stock properly just before. Loading the old system's wrong stock into the new system is a reliable way to lose everyone's trust in the first week.

## Rehearse, twice

Do the entire move in a test copy, with a clock running. The first time you will find that names contain strange characters and that 200 items have no unit. The second time you will find out whether it fits into a weekend. Keep a written list of steps with a name beside each.

## Close the old system

From the first morning, the old one is for reading only. People will want to run both "for safety". In practice, both then get half the attention and neither is right. If you must overlap, set an end date of two weeks, and write it on the wall.
