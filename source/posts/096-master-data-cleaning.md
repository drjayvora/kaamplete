title: The same item with four names: cleaning your master data
seo: Master data cleaning for items and customers
desc: Bolt 8mm, M8 bolt, BOLT-8 and "small bolt". How duplicates cost you stock and discounts, and a clean-up you can finish in two weeks.
cat: Systems
service: erp
related: reduce-data-entry-errors, crm-data-migration, erp-data-migration
ask: Lists nobody trusts?
date: 2026-12-31
art: tiles tag box dots mag list
short: Freeze new entries, agree a naming pattern, join duplicates and block the rest. Give the list one owner.
---
The store orders 500 bolts. There are already 800 on the shelf, listed under another name.

Your master data is the set of lists that everything else refers to: items, customers, suppliers, prices. It is dull, nobody owns it, and every mistake in it is repeated in each order, bill and report.

## What it costs you

- **Money on the shelf.** The same thing is bought twice.
- **Lost discounts.** You buy 10,000 a year but the supplier sees four orders of 2,500.
- **Wrong reports.** Your best-selling product is in fifth place, because it is split into three.
- **Failed tax entries.** A wrong HSN code or GSTIN comes back to you at the worst moment.

## Find the damage

Export the item list and sort it by name. Read two hundred lines. You will need no further persuasion.

Then look for near-twins with a little help. AI is good at this. Give it the list and ask it to group the items that are probably the same and say why. It will find that "SS Bolt M8x40" and "Bolt steel 8mm 40" belong together. Let a person who knows the shelf make the decision, because M8x40 and M8x45 look alike to a machine and are not alike at all to a mechanic.

## Agree on a pattern

::: compare Names that hide, names that help
As typed by whoever was there | By a pattern: thing, size, material, finish
small bolt | Bolt, M8 x 40, steel, zinc
Paint white 1L new | Paint, white matt, 1 litre
A4 rim | Paper, A4, 75 gsm, 500 sheets
:::

The thing itself comes first, so that all the bolts sit together. Keep codes short and without meaning. A code that says "BLT-WH2-2023" becomes untrue when the bolt moves to warehouse three. Let the name carry the meaning and the code just be a number.

## Two weeks

::: flow From four names to one
Freeze | New items only through one person, from today.
Sort | Heaps: used this year, not used, never heard of it.
Merge | Join the twins. Keep one, block the others.
Fill | Unit, tax code, supplier, reorder point.
Guard | A short form for new items, with a duplicate check.
:::

Begin with items used in the last twelve months. That is usually a fraction of the list. Block the rest and do not delete them, since old bills still point to them.

## Units deserve a paragraph

Bought in boxes, stored in pieces, sold in kilos. If the system does not know that a box holds 144, your stock will be wrong by a factor of 144. Decide on one stock unit for each item and write down the conversions. Check the twenty items with the highest value by hand.

## Keep it clean

Give the lists to someone by name. It may take them an hour a week. They approve new entries, and once a month they look at the newest twenty. Without this, you will be doing the clean-up again in two years.

It is not glamorous work. It is also the reason that some companies' automation runs quietly while others' produces a nicely formatted mess.
