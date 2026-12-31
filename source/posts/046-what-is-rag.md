title: How AI can answer from your own documents
seo: What is RAG? Explained for business, not coders
desc: Retrieval-augmented generation in plain words: how it works, why it reduces made-up answers without ending them, and what decides the quality.
cat: AI
service: ai-assistants
related: knowledge-base-for-ai, ai-hallucinations-explained, fine-tuning-vs-rag-vs-prompting
ask: Want answers from your own files?
date: 2026-12-31
art: flow mag book chat
short: The system finds the right pages first and the AI answers only from them. It reduces invented answers but does not end them.
---
Give a clever student a closed-book exam on your company's leave policy and you will get a confident essay about leave policies in general. Give them the policy and an open-book exam, and you get the right answer with a page number.

That is all RAG is. The letters stand for retrieval-augmented generation. It means: find the right pages first, then write the answer from them.

::: flow An open-book answer
Ask | "Can a trainee carry leave into next year?"
Find | The system pulls the three most relevant passages.
Read | The AI sees the question and those passages only.
Answer | Two sentences, with a link to the clause.
Or not | If nothing fits, it says so and names a person.
:::

## Why companies like it

You do not have to train a model. Your documents stay in your control. When the policy changes, you replace the file and the answers change the same day. And because each answer can show its source, people can check it in seconds.

## What it does not fix

It reduces made-up answers. It does not end them. Researchers at Stanford tested well-known legal research tools that work in this way and found that they still gave false or unsupported answers in more than 17 per cent of cases, and one of them in more than 34 per cent. These were expensive products built for lawyers.

Two things go wrong. The search brings back the wrong page, so the answer is faithful to the wrong source. Or the right page is there and the AI misreads it. The first is far more common in company documents, and it is the one you can do something about.

## Quality is decided before the AI

- **One version of each thing.** If three price lists exist, the system may choose the oldest.
- **Clear headings.** Text is cut into passages. A passage that says "this does not apply to the above" is useless on its own.
- **Real tables and text.** A scan of a photocopy is a poor source.
- **Dates and owners.** Every document should say when it was last checked, and by whom.
- **Access rules.** If a person may not open the salary file, the assistant must not quote it to them.

The last one is a design decision. Ask about it on the first day.

## How to judge one

Write down thirty questions that people really ask. For ten of them, make sure your documents do not contain the answer. Those ten are the most interesting. A good assistant says "I could not find this." A poor one makes something up, and you want to know which one you are buying.

Then open the source behind each answer. If the link does not support the sentence, count it as wrong, even if the answer happens to be true.

## Start with one shelf

Do not load the whole company drive. Choose one shelf that is clean and often used, such as HR policies or product specifications. Make that excellent. People will ask you to add the next one, and by then you will know how. There is more on this in [getting your documents ready](b:knowledge-base-for-ai).

## Sources
- [Stanford HAI, "AI on Trial: Legal Models Hallucinate in 1 out of 6 (or More) Benchmarking Queries"](https://hai.stanford.edu/news/ai-trial-legal-models-hallucinate-1-out-6-or-more-benchmarking-queries).
