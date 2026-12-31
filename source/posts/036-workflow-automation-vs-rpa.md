title: Workflow automation or RPA? The difference in plain words
seo: Workflow automation vs RPA: which do you need?
desc: One connects your systems behind the scenes. The other copies what a person does on screen. When each makes sense, and when neither does.
cat: Automation
service: process-automation
related: api-integration-explained, exception-handling-in-automation, no-code-tools-and-their-limits
ask: Not sure which kind you need?
date: 2026-12-31
art: pair link lap
short: Workflow automation connects systems directly. RPA clicks on screens like a person, so use it as a bridge when no connection exists.
---
Imagine moving water between two tanks. You could connect them with a pipe. Or you could build a robot that carries a bucket, using the same door and ladder that a person would use.

Workflow automation is the pipe. RPA, robotic process automation, is the robot with the bucket.

## How they differ

::: compare Pipe or bucket
Workflow automation | RPA
Systems talk directly to each other | Software clicks and types on the screen
Needs a connection point in each system | Works even when there is none
Carries on when a screen changes | Can break when a button moves
Changes the way work flows | Speeds up the way it already flows
Good for years | Good as a bridge
:::

RPA's strength is that it needs nothing from the other system. If you have software from 2009 with no way to connect, or a government website with only a form, a screen robot may be your only choice.

Its weakness is the same thing. It depends on how a screen looks. A new pop-up, a slow page or a changed layout, and it stops or, worse, types in the wrong box.

## Which should you choose?

Ask in this order.

**Can this step simply go?** The best automation is a step that no longer exists.

**Can the systems connect?** Look for the words API, webhook or integration in the documentation, or ask the vendor. If yes, use the pipe. My guide to [how systems connect](b:api-integration-explained) explains what to ask for.

**Can you import and export files?** A file that moves on its own every night is old-fashioned and very dependable.

**None of these?** Now think about RPA. Choose a task that is stable, repeated often and easy to check.

## Where AI changes the picture

Classic RPA follows a script. Newer AI tools can look at a screen and work out where to click, so they cope better with small changes. They are also slower, cost more per run, and can make a mistake no script would make. Use them where a person can see the result before it counts, and be careful with anything that sends money.

## Questions for a vendor

1. What happens when the screen changes? Who notices, and who pays for the fix?
2. How does it log in, and where is the password kept?
3. Can I see what it did last Thursday at 4 pm?
4. What does it cost per year for ten times the volume?

If the answer to the first question is vague, plan for repairs in your budget.

## A sensible mix

Many companies end up with both: proper connections for the main flow, and one or two screen robots for the old system that will be replaced in a couple of years. That is fine, as long as someone keeps a list of the robots. The trouble starts when a robot built by a colleague who has left is quietly filing your returns, and nobody knows where it runs.
