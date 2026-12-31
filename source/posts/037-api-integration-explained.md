title: APIs explained for people who sign the cheque
seo: What is API integration? A guide for owners
desc: What it means when two systems connect, what to ask a vendor, what tends to go wrong, and why the cheapest link is not always the best one.
cat: Systems
service: custom-apps
related: workflow-automation-vs-rpa, no-code-tools-and-their-limits, single-source-of-truth
ask: Systems that do not talk to each other?
date: 2026-12-31
art: loop plug db cloud
short: An API is a list of requests one system agrees to answer. Before paying, ask what is on the list and which system wins when two disagree.
---
Your web store knows about an order. Your accounts software does not. Someone copies it across every evening. When a developer says "we can do an API integration", they mean that this person can stop.

## The waiter, in brief

An API is a set of requests that one system agrees to answer. Think of a restaurant. You do not walk into the kitchen. You choose from the menu, the waiter takes the order, and the dish comes back. The menu is the important part: you can ask only for what is on it.

So "it has an API" is not the end of the conversation. What is on the menu? Some systems let you read orders but not create them. Some leave out exactly the field you need.

## Pull or push

There are two ways to stay up to date. In the first, your system asks every few minutes whether anything is new. In the second, called a webhook, the other system tells you the moment something happens. Push is quicker and lighter. Pull is simpler and forgiving. Many good designs use push for speed and one nightly pull to catch anything that was missed.

## What to ask before you pay

- Does the API cover the exact things we need, in both directions?
- Is it included in our plan, or does it cost extra?
- Is there a limit on requests per minute or per day?
- Which system is right when the two disagree?
- What happens to an order that arrives while the other side is down?
- Who gets a message if it fails at night?

The fourth question is the one people forget, and it causes the most arguments. Decide for each kind of data which system is the master. Customer addresses come from here, stock counts from there. The other system follows and never overrides.

::: flow A connection that can be trusted
Event | An order is placed in the store.
Check | Is it new? Is anything missing?
Pass | It is created in accounts, once only.
Confirm | The new number is written back.
Watch | Anything that failed is retried, then reported.
:::

"Once only" sounds like a small thing. Without it, a retry after a slow reply creates the order twice.

## Why one link costs more than another

Connecting two systems is not a fixed job. It costs more when names do not match (your store says "Blue, L" and accounts says "TSH-044-B"), when units differ, when old records are messy, or when the vendor's documentation is wrong. Most of the work is agreeing on meaning. The code comes last.

## Do not connect everything

With five systems there are ten possible pairs, and every link needs looking after. Connect the two or three that remove the most copying. If you find yourself planning the seventh link, the better question may be whether you need so many systems, or whether [one shared system](b:what-is-erp) should replace a few.
