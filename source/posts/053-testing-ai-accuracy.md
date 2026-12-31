title: How to test an AI tool with fifty examples and a spreadsheet
seo: How to test AI accuracy before you rely on it
desc: Do not trust the demo or your gut. Build a small set of real cases, score them honestly, and know which mistakes matter before you go live.
cat: AI
service: ai-assistants
related: ai-hallucinations-explained, why-ai-pilots-fail, how-to-choose-an-ai-vendor
ask: Want proof before you rely on it?
date: 2026-12-31
art: fan list spark mag
short: Write the right answers to fifty real cases first, then mark each reply right, close, wrong or harmful. Compare with your team, not with perfection.
---
Someone tries an AI tool with three questions, gets three good answers and says it works. Someone else tries three, gets one silly answer and says it does not. Both are judging a book by one page.

Fifty examples and an hour of scoring will tell you more than a month of opinions.

## Build the set

Take fifty real cases from the last three months. Not the best ones. Pick about 30 ordinary ones, 15 awkward ones and 5 that should be refused or passed to a person.

For each one write the right answer yourself, before you see what the tool says. This is the step people skip, and without it you will find yourself agreeing with whatever appears on the screen.

Lock the list. Do not show it to the vendor, for the same reason that teachers do not hand out the exam.

## Score in three colours

::: flow Marking one answer
Right | Correct, complete and usable as it is.
Close | Correct, but needs a small edit.
Wrong | False, missing something that matters, or refused for no reason.
Harmful | Wrong in a way that would cost money or trust.
:::

Keep "harmful" separate. A tool with 90 right and 10 harmless errors may be fine. A tool with 97 right and 3 answers that promise refunds you do not give is not.

## Read the pattern, not only the score

Sort the wrong ones and look for what they share. Are they all in one language? One product? All long questions? A cluster is good news, because it can usually be fixed or fenced off. Mistakes scattered at random are harder.

## Compare with today, not with perfection

Give the same fifty cases to the people who do the work now. They will not score 100 either. If your team gets 92 and the tool gets 90 in a tenth of the time, with a person checking the odd ones, that is a good deal. If you compare it only with perfection, you will never use anything.

## Small numbers can fool you

With fifty cases, a score of 90 per cent does not mean exactly 90. The true figure could reasonably be anywhere from about 79 to 96. So do not choose one tool over another because it scored 91 against 89. Look for big gaps and for harmful errors. If the decision is a costly one, use two hundred cases.

::: sum How far can you trust the score?
n | Cases tested | 50
right | Of these, right | 45
= score | Score | right/n*100 | {0}%
= lo | The true figure could be as low as | (right/n+1.9208/n-1.96*(right/n*(1-right/n)/n+0.9604/n**2)**0.5)/(1+3.8416/n)*100 | {0}%
= hi | Or as high as | (right/n+1.9208/n+1.96*(right/n*(1-right/n)/n+0.9604/n**2)**0.5)/(1+3.8416/n)*100 | {0}%
:::

## Keep the set and run it again

This is the best part. The provider will update the model. Someone will improve the instructions. Each time, run the same fifty and compare. What used to be right sometimes breaks. Without the set you would hear about it from a customer.

After launch, add to it. Whenever the tool gets something wrong in real life, that case joins the list. After six months you will have a test that nobody can buy, made of your own company's difficult days.

One spreadsheet, five columns: the question, the right answer, the tool's answer, the colour, the note. That is all the equipment you need.
