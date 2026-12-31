title: OEE for a small workshop, with a pencil
seo: OEE calculation with example for small factories
desc: Is the machine busy, or is it productive? How to calculate OEE in five minutes a shift, a worked example, and why 85 per cent is not your target.
cat: Stock
service: dashboards
related: bill-of-materials-explained, kpis-for-small-business, job-work-gst-tracking
ask: Want machine data without the paperwork?
date: 2026-12-31
art: hero gear chart clock
short: OEE is availability times performance times quality. Work it out for your bottleneck machine only, and compare it with its own last month.
---
The machine runs all day. It is noisy, it is warm, and everybody near it looks busy. Still, at the end of the shift there are fewer good parts than there should be. Where did they go?

OEE, overall equipment effectiveness, answers this with three questions.

- **Availability.** Was it running when it should have been?
- **Performance.** Was it running as fast as it can?
- **Quality.** Were the parts good?

Multiply the three, and you have OEE.

## One shift, worked out

A shift has 480 minutes. Minus 30 for a planned break leaves 450.

The machine stood still for 60 minutes: a tool change and a wait for material. It ran for 390. **Availability: 390 ÷ 450 = 87%.**

It can make 2 parts a minute, so 780 in 390 minutes. It made 660. **Performance: 660 ÷ 780 = 85%.**

Of these 660, 33 were rejected. **Quality: 627 ÷ 660 = 95%.**

**OEE = 0.87 × 0.85 × 0.95 = about 70%.**

::: bars Where the shift went
Availability | 87
Performance | 85
Quality | 95
OEE, all three together | 70 | x
:::

Each of the three looks respectable. Together, almost a third of what was possible has gone. That is the point of multiplying.

::: sum Work out your own shift
plan | Planned minutes, without breaks | 450
stop | Minutes it stood still | 60
speed | Parts a minute it can make | 2
made | Parts made | 660
bad | Parts rejected | 33
= av | Availability | (plan-stop)/plan*100 | {0}%
= pf | Performance | made/((plan-stop)*speed)*100 | {0}%
= ql | Quality | (made-bad)/made*100 | {0}%
= oee | OEE | av*pf*ql/10000 | {0}%
= lost | Good parts you did not get | plan*speed-(made-bad) | {0} | none
:::

## Forget the world record

You will read that 85 per cent is "world class". The figure comes from large factories that make the same thing all day. If you make short runs with many changes, 60 may be excellent. Compare your machine with itself last month and with nothing else.

And do not calculate one OEE for the entire workshop. Do it for the machine that everything has to wait for. Improving a machine that is not the bottleneck only produces a larger pile in front of the next one.

## With a pencil first

Hang a sheet on the machine. Three things per shift: parts made, parts rejected, and a tick for each stop with its reason. Give a short list of reasons.

::: fork Reasons for stops, and what helps
Changing tools | Prepare the next set while it is running
Waiting for material | Have it there an hour before
Waiting for someone to decide | Give the operator the right to decide
Breakdown | Regular care, a spare part in the drawer
Small jams | Note them. They add up to the most
:::

After two weeks, add up the minutes per reason. The longest bar is your next project. You will not need software to find out that a machine stands still for 40 minutes a day because the fork lift is somewhere else.

## When to automate

When people fill in the sheet and use it, a small sensor can count the parts and stops, and the operator only has to give the reason on a tablet. Doing it the other way round, sensors first, gives you precise figures that nobody has asked for.

## Be careful with it

Never use OEE to judge the operator. Most losses are decided in the office: the order of jobs, the material, the maintenance that was put off. If people are blamed for the number, stops will be noted as "break" and rejects will disappear into a bin. You will then have a wonderful OEE and still too few parts.

Ask, "What stopped you today?", write the answer down, and remove it. The number will follow.
