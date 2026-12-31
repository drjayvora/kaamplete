title: Prompt, search or train? Three ways to make AI know your business
seo: Fine-tuning vs RAG vs prompting, simply put
desc: You probably do not need to train a model. What each approach is for, what it costs in effort, and a quick way to choose the right one.
cat: AI
service: ai-assistants
related: what-is-rag, how-to-write-prompts-for-work, ai-cost-for-small-business
ask: Unsure which approach you need?
date: 2026-12-31
art: stairs chat mag gear
short: Start with clear instructions, add search when it lacks facts, and train only for a narrow job at high volume.
---
"We want to train AI on our company data." It sounds sensible. In most cases the person wants something simpler, cheaper and better: an AI that can look at their data when it answers.

There are three ways to get a general AI to do your particular work. Think of a new employee.

::: compare What you give the new employee
Instructions on a page | A bookshelf
Prompting | Search, also called RAG
"Write like this, avoid that" | "Look it up here before you answer"
Ready the same day | Ready in weeks
Good for style and simple rules | Good for facts that change
:::

The third way is a course that changes how they think. That is fine-tuning. You show the model hundreds or thousands of examples until your way of doing something becomes second nature.

## What each is for

**Prompting** covers tone, format, steps and limits. If you can explain it on two pages, start here. Many companies never need more.

**Search** covers knowledge: prices, policies, product details, past cases. The facts stay in your documents, so when they change the answers change, and each one can point to its source. I explain it in [how AI answers from your own documents](b:what-is-rag).

**Fine-tuning** covers behaviour that is hard to describe but easy to show. Sorting messages into your own forty categories. Writing in an unusual fixed format, thousands of times a day. Making a small, cheap model do one narrow thing as well as a large one.

## The common misunderstanding

Fine-tuning is a poor way to teach facts. If you train a model on your price list, it will half-remember the prices, mix a few up, and go on quoting the old ones after you change them. It cannot tell you where an answer came from. For knowledge, use the bookshelf.

## Choosing

Ask these in order and stop at the first yes.

1. Does a clear page of instructions with three good examples solve it? Then you are finished.
2. Is it failing because it lacks information? Add search.
3. Does it have the information but keep getting the style or the format wrong, even with examples? Consider fine-tuning.
4. Is it good, but too slow or too costly at your volume? Fine-tuning a smaller model may help.

::: flow Cheapest first
Prompt | An afternoon, and no new systems.
Examples | Add five good ones to the prompt.
Search | Connect the right documents.
Train | Only for a narrow job at high volume.
:::

## The cost people miss

Training is not a one-time event. When a better base model comes out, which happens several times a year, your trained version stays behind until you do it again. You also need a good set of examples, and preparing 500 clean ones is often more work than the training itself.

A prompt and a tidy bookshelf move to a new model in a day.

So when someone proposes to train a model for you, ask what they tried first and where it fell short. If they have a clear answer with examples, listen. If the answer is that training sounds more serious, keep your money.
