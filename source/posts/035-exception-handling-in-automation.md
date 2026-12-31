title: What should happen when the automation gets stuck?
seo: How to handle exceptions in workflow automation
desc: The normal case is easy to automate. The odd ones decide whether people trust it. How to list exceptions, route them and make them fewer over time.
cat: Automation
service: process-automation
related: keeping-a-person-in-the-loop, how-to-map-a-business-process, workflow-automation-vs-rpa
ask: Worried about the odd cases?
date: 2026-12-31
art: hero bolt bell per
short: Every stuck case should reach a named person with the reason in plain words and a time limit. Write rules only for frequent ones.
---
A demo shows an order arriving, flowing through six steps and turning into a bill. Everyone claps. Then real life sends an order with two delivery addresses, a customer who wants half next month, and a product code that was retired in March.

If the automation stops silently at that point, it is worse than no automation, because everybody believes the order is being handled.

## List them before you build

Ask the people who do the work: "When did this last not go to plan?" Then ask again. Look through their emails for the words "but", "except" and "this time". You will gather twenty or thirty cases.

Now count how often each one happens. You will nearly always see that a few cases cover most of the trouble.

::: fork Four ways to treat an exception
Happens weekly, always solved the same way | Write a rule. It is no longer an exception
Happens weekly, needs judgement | Send to a person with the facts attached
Happens once a year | Handle by hand. Do not build for it
Should never happen | Stop, tell someone at once, and keep a record
:::

The third row saves the most money. Building for every rare case can cost more than the main flow did.

## A good handover

When something goes to a person, it should arrive ready to solve. That means:

- What was being done, and for whom.
- Exactly why it stopped, in ordinary words. "The price on the bill is ₹40 higher than on the order", not "Error 409".
- The two or three likely actions, as buttons.
- How long it has been waiting.

After the person decides, the flow should carry on from that point. If they have to finish everything by hand, they will start doing the whole job by hand.

## Nothing waits forever

Give every stuck item an owner and a time limit. If it is untouched for four working hours, it moves to someone else. Send one summary each morning of what is still open. A shared list that belongs to everyone belongs to nobody.

## Plan for the bad day

Sometimes it is not one order but the whole connection. The bank's system is down, or a password has expired. Decide now how you will notice. The best check is a small one: if no orders have come through by 11 am on a working day, tell someone. Silence is a signal.

Also write down how to do the job by hand for a day. Keep that page somewhere you can reach when the system is off.

## Make the list shorter

Once a month, look at what went to people and why. Choose the most common reason and remove it, either with a new rule or by fixing something earlier, such as a form that let customers leave out the PIN code.

Do not aim for zero. A system that never asks for help is probably making decisions it should not. The point is that [people spend their time on the cases that need them](b:keeping-a-person-in-the-loop).
