title: Testing new software before it tests you
seo: User acceptance testing: a guide with examples
desc: UAT is the last chance to find problems cheaply. Who should test, how to write a test from a real day, and how to decide whether to go live.
cat: Planning
service: custom-apps
related: erp-data-migration, change-management-for-new-software, how-to-write-software-requirements
ask: Going live soon?
date: 2026-12-31
art: hero list lap flag
short: Run about twenty real, awkward cases from start to finish, and agree beforehand what would stop the launch.
---
The supplier says that the software is ready. Your team clicks around for an hour, says it looks nice, and signs. On the first real day, someone tries to enter a return without a bill, and there is no button for it.

User acceptance testing means that the people who will use the system try to do their real work in it before it counts. It is less about finding bugs and more about finding surprises.

## Test days, not buttons

The supplier has tested the buttons. You should test a Tuesday.

Take real cases from last month, with their papers. Not the clean ones. For each, write one line: "Meera Textiles orders 60, wants 20 now and 40 next week, pays half in advance." Then sit down and do it from beginning to end, through every department, to the money in the bank.

::: compare Two kinds of test
Weak | Strong
Check that the order screen works | Enter the Meera order and deliver it in two parts
Test the discount field | Give 7% when the limit is 5%. What happens?
Verify reports | Does the month's total match what accounts had?
Login works | Log in as the store assistant. Can you see salaries?
:::

Twenty strong cases beat two hundred weak ones. Include at least five of your worst memories.

## Who should do it

The people who will use it, and not only the keen ones. One from each step, plus the person who always finds a way to break things. Give them proper time. Half a day a week for three weeks is better than "when you have a moment".

Do not let the supplier drive the mouse. If someone cannot manage without help, you have found something.

## Write down what happens

One shared sheet, one line for each problem: what I did, what I expected, what happened, a photo of the screen. Then sort.

::: matrix What to do with each problem
Stops work, no way round | Fix before launch. No discussion. | best
Stops work, there is a way round | Fix within two weeks. Write down the way round.
Annoying | Put it on the list. Look again after a month.
A new idea | Thank them. It is not a problem, it is phase two.
:::

The last box saves projects. During testing people think of wonderful additions. Each one delays the launch and brings new problems.

## Say yes or no

Agree on the rule at the beginning: "We go live when all twenty cases pass and there are no problems in the first group." Then on the day it is a matter of counting, and not of nerves or of who is most tired.

If you are not ready, move the date. A two-week delay is forgotten by summer. A bad first week is remembered for years, and people use it as the reason not to trust the system.

## One more test, often forgotten

Turn off the internet in the middle of an order. Enter the same bill twice. Ask two people to edit the same record at once. Print something on the old printer in the store. These four little cruelties find real problems, and it is a pleasure to discover them while it still does not matter.
