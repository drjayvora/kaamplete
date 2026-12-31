title: Site visits and inspections in places with no signal
seo: Offline field inspection app: what it needs
desc: Basements, tunnels, rural sites. How an app for field teams should work offline, which details save time, and what to try before building one.
cat: Systems
service: custom-apps
related: mobile-app-vs-web-app, how-to-write-software-requirements, automation-for-construction
ask: Field reports arriving on Friday?
date: 2026-12-31
art: hub phone pin list cloud wrench
short: Everything must open and save on the phone, show what is waiting and send itself later. Try a ready-made form app for a month first.
---
An engineer finishes checking a lift in a basement. She fills in the report on her phone and presses "save". A small wheel turns, and turns. She goes upstairs, the app has started again, and the report is gone.

She will use paper tomorrow. She will be right.

If your people work where the network does not, offline is not an extra. It is the first thing to get right.

## How it should behave

::: flow A visit with no signal
Morning | The day's jobs and drawings are loaded at the office.
On site | Everything opens and saves on the phone itself.
Always | The screen shows what is saved and what is not yet sent.
Signal returns | It sends by itself, small things first, photos last.
Office | The report is ready before she is back.
:::

The third line builds trust. A small mark, "3 reports waiting to be sent", keeps people calm.

## Two people, one job

What happens if the office changes the address while she is offline and adds a note? The app must not simply let the last one win. For most teams a simple agreement is enough: the office owns the plan, and the engineer owns the report. If both have touched the same field, show it to a person. Ask your developer about this in the first meeting. If they look surprised, ask someone else.

## Details that save minutes

- **Large buttons.** Gloves, sun, dust.
- **Photos linked to the question.** Not twenty pictures at the end, but one at "Condition of the cable".
- **Last time's answer next to this time's.** "Oil level was 60% in March."
- **Only ask what applies.** If there is no pump, skip the pump page.
- **Speak it.** Dictating a remark is quicker than typing with a thumb. AI can tidy it into a sentence afterwards, and she can check it.
- **Sign on the glass,** and the customer gets the report before she has closed the door.

Time and place can be recorded automatically. Tell people that you do this, why, and that it stops when the job does. If they feel watched, they will find a way round it.

## Use what happens to the data

A report that only gets filed is a waste. Let the app start something: a fault creates a repair job, a part that was used reduces the stock in the van, a finished visit creates the bill. That is where the money is, not in saved paper.

## Before you build

Try a ready-made form app for a month with three people and one kind of visit. It costs little. You will find out which questions nobody answers, where there really is no signal, and how long it takes. Many teams discover that the standard tool is good enough. The others go to a developer with [an excellent brief](b:how-to-write-software-requirements).

If you do build, take the developer along on a visit. Into the basement, with the gloves on. An hour there is worth more than ten meetings, and nobody who has been there will ever design a small button again.
