title: When to reorder: the formula, with a box of filters
seo: Reorder level formula with a worked example
desc: Too early ties up cash, too late loses the sale. How to work out the reorder point and safety stock, and when to ignore the formula.
cat: Stock
service: erp
related: abc-analysis-inventory, cycle-counting-stock-accuracy, dead-stock-what-to-do
ask: Running out of what sells?
date: 2026-12-31
art: hero boxes bell calc
short: Reorder level is daily use times delivery days, plus safety stock. Compare it with stock plus orders on the way, minus what is promised.
---
Two things can go wrong with stock, and most companies manage both at once: shelves full of things that nobody wants, and nothing left of the thing everyone does.

The reorder level is the number on the shelf at which you should place the next order. It is simple arithmetic.

**Reorder level = daily use × days until delivery + safety stock**

## A worked example

You sell 12 filters a day on average. The supplier needs 10 days. While you wait, you will sell about 120.

If everything were average, you could order when 120 are left, and the new ones would arrive as the last one leaves. But some weeks are busy, and some trucks are late. So you add a cushion.

A practical way to work out the cushion uses the worst that normally happens. On busy days you sell 18, and in bad times delivery takes 14 days.

::: flow From guess to number
Normal need | 12 a day × 10 days = 120
Bad case | 18 a day × 14 days = 252
Cushion | 252 − 120 = 132
Reorder at | 120 + 132 = 252 filters
:::

As you see, the reorder level is then simply the bad case. That is a careful choice and an expensive one. For something cheap that customers get angry about, do it. For something expensive or rarely missed, use half of the cushion and accept that you will run out now and then.

::: sum Work out your own reorder level
use | Sold on a normal day | 12
days | Normal delivery, days | 10
busy | Sold on a busy day | 18
slow | Slow delivery, days | 14
= need | Normal need | use*days | {0}
= safe | Full cushion | busy*slow-need | {0} | none needed
= mid | With half the cushion | need+safe/2 | {0}
= lev | Reorder at | need+safe | {0}
:::

## Count what is already coming

Compare the level with **what is on the shelf, plus what is on order, minus what is promised**. If you look only at the shelf, you will order twice because the first order has not arrived. If you forget what is promised, you will sell the same filters to two people.

## Where the formula fails

::: fork When not to trust it
Seasonal goods | Use last year's same weeks, not the yearly average
New products | No history. Order little and look weekly
One customer takes most of it | Call them. It beats any formula
Sold twice a year | Do not stock it. Order when asked
Short shelf life | The expiry date decides, not the formula
:::

## The numbers behind it

Daily use should come from your sales and leave out the one giant order in May. Delivery time should be what really happened over the last ten orders, not what the price list says. Most people are surprised by the second. Suppliers who promise 7 days often take 11, and the difference has been hiding in your "unexpected" shortages.

## Let the system watch

No one can keep an eye on 3,000 items. Software can compare every item with its level each night and suggest a list of orders in the morning, grouped by supplier. Someone should look at the list, because they know that there will be a holiday next week.

Set levels carefully for the items that matter most, which you can find with an [ABC analysis](b:abc-analysis-inventory). For the rest a rough rule is enough. Look at all levels again every three months. A level that was right in January may fill your warehouse in June.

And check one thing before you trust any of this: is the number on the screen the number on the shelf? If not, [begin with counting](b:cycle-counting-stock-accuracy).
