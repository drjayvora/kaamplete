title: Can AI read our paperwork? What document AI does well
seo: OCR and document AI for invoices, explained
desc: From old text scanning to AI that understands a bill. What accuracy to expect, which documents still cause trouble, and how to test it fairly.
cat: AI
service: process-automation
related: reduce-data-entry-errors, invoice-approval-automation, testing-ai-accuracy
ask: Buried in bills and forms?
date: 2026-12-31
art: flow doc spark db
short: It reads printed bills and forms well and marks what it doubts. Check the arithmetic by rule and let a person see only the doubtful fields.
---
Older scanning software could turn a picture into letters. It would read "12/03/26" perfectly and have no idea whether that was the bill date, the due date or a batch number.

Document AI adds the second part. It works out what each piece means. Show it a bill it has never seen and it can usually find the supplier, the total, the tax and the line items, without anyone drawing boxes on a template.

## What it does well

Clean, printed, single-page documents in a common layout are close to a solved problem. Bills from regular suppliers, bank statements, purchase orders and printed forms are all good candidates.

## What still causes trouble

- Handwriting, especially numbers squeezed into small boxes.
- Photos taken at an angle, in poor light, with a thumb on the corner.
- Tables that run over several pages.
- Rubber stamps on top of the amount.
- Pages with several languages.
- Two documents scanned as one file.

None of these are hopeless. They need a person to look, so plan for that and do not be surprised by it.

## Accuracy is not one number

A vendor says 98 per cent. Of what? If it means characters, a 15-digit number could be wrong quite often. If it means fields, a bill with 20 fields would contain a mistake about a third of the time.

Here is that sum: 0.98 multiplied by itself 20 times is about 0.67. So 67 bills in 100 would be entirely right.

::: sum Try it with your own bills
right | Fields read correctly, % | 98
fields | Fields on each bill | 20
bills | Bills a month | 500
= ok | Bills with nothing to fix | 100*(right/100)**fields | {0}%
= fix | Bills a month a person must correct | bills*(1-ok/100) | {0}
:::

Ask about the fields that matter to you, and ask how many whole documents come through with nothing to fix.

## Let it say "I am not sure"

The useful feature is not the reading. It is the confidence mark. Good tools tell you which fields they doubt.

::: flow A sensible reading line
Receive | Bills arrive in one mailbox or one folder.
Read | Fields are filled, each with a confidence mark.
Check | Rules test it: do the lines add up to the total?
Look | A person sees only the doubtful fields.
Pass | Clean data moves on to approval.
:::

The checking step is ordinary arithmetic and does a great deal. If the lines plus tax equal the total, the reading is very likely right, whatever the confidence says.

## Test it on your worst pile

Do not let anyone demonstrate on their own samples. Take fifty of your real documents, including ten ugly ones. Write down the right answers yourself. Then compare. My note on [testing AI fairly](b:testing-ai-accuracy) shows how to keep score.

## Ask where the documents go

Bills and identity papers hold private details. Find out where they are processed, how long copies are kept, and whether they are used to train the vendor's models. Get the answer in writing.

And look upstream too. If your ten largest suppliers can send the data itself, as a file and not a picture, there is nothing to read. Reading paper is clever. Not needing paper is better.
