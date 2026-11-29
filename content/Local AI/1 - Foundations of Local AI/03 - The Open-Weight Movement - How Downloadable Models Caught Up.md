## A Torrent Link on a Message Board

On 24 February 2023, Meta announced LLaMA, a family of language models, and said it would share the weights with approved researchers who applied for access. It was meant to be a controlled release: fill in a form, wait for a decision, download under conditions.

About a week later, in early March, a download link for the full set of weights appeared on the anonymous message board 4chan, spread as a torrent. Within days, hobbyists were running the models on ordinary computers. A few weeks after that, a team at Stanford showed that LLaMA's smallest model could be taught to follow instructions by training it on about 52,000 examples, at a cost they reported as under 600 US dollars. The result, called Alpaca, behaved a little like the hosted chatbots everybody was talking about, and it was built by a university group with a modest budget.

The leak was an accident, but the demand it revealed was not. There were many people who wanted to run, study and change these models themselves, and within a year Meta and several other companies were releasing weights on purpose. That change, from "AI is something you rent" to "AI is something you can download", is the **open-weight movement**, and it is the reason a course on local AI is possible at all.

<!-- Visual: a timeline from 2023 to 2025 with milestone markers: LLaMA (Feb 2023), Llama 2 (Jul 2023), Mistral 7B (Sep 2023), Llama 3 (Apr 2024), DeepSeek-R1 (Jan 2025), each marker labelled with its name and date only. -->

## What "Open-Weight" Gives You, and What It Does Not

The phrase is exact. An **open-weight** model is one whose trained weights are published for anyone to download, within the terms of a licence. You get the file of numbers, plus the small files that describe how to run it: the vocabulary it uses and its configuration.

What you usually do not get is the recipe. The data the model was trained on is normally not published, and often the code and settings used to train it are not either. So you can run the model, measure it, fine-tune it and build products on it, but you cannot rebuild it from scratch, and you cannot inspect exactly what it learned from.

| You normally get | You normally do not get |
| --- | --- |
| The weights, as downloadable files | The training data |
| The tokenizer and configuration files | The full training code and settings |
| A model card describing size and use | A guarantee about what the model memorised |
| A licence stating what you may do | The right to do anything you like, in most cases |

This is different from **open source** in the strict sense, where the whole recipe is published. The difference matters for licences, which is why a model's licence is worth reading before you build on it. The working definition is this: open-weight means you hold the finished product, not the factory.

## Four Releases That Moved the Line

A few releases mark the steps by which downloadable models went from curiosity to practical tool.

| When | Release | Why it mattered |
| --- | --- | --- |
| Feb 2023 | Meta LLaMA | Showed that a model of a few billion weights, trained on enough text, could be strong. Access was restricted to researchers, and the weights leaked. |
| Jul 2023 | Meta Llama 2 | Published openly with a licence that allowed commercial use, so companies could build on it without asking. |
| Sep 2023 | Mistral 7B | A 7B model from a small French start-up, released under the permissive Apache 2.0 licence, that matched or beat larger models of its time. |
| Jan 2025 | DeepSeek-R1 | A reasoning model from a Chinese lab, released with an MIT licence, which showed that open weights could reach the front of the field on hard problems. |

Between these came many more: Meta's Llama 3 family in 2024, Google's Gemma models, Alibaba's Qwen models, Microsoft's Phi models and others. The dates and names change every few months, and a table like this ages quickly. The pattern is the lasting thing: each new release at a given size usually beats the previous one, and the sizes that fit a laptop keep getting better.

## Why the Gap Kept Shrinking

The best hosted models are still ahead of the best open ones on the hardest tasks in most comparisons. But the distance between "what you can download" and "what you can rent" kept narrowing, for reasons you can name.

**Training on more text for longer.** Early thinking held that a model of a given size should be trained on a modest amount of data. Later work showed that smaller models trained on much more data than that keep improving. A model that is cheap to run, because it is small, can still be strong because it was fed generously.

**Better data.** Careful filtering of the text a model learns from helps more than people first expected. A smaller amount of clean text can beat a larger heap of noisy text.

**Learning from bigger models.** A small model can be trained on the outputs of a larger one, a technique called **distillation**. The smaller model picks up a good share of the larger one's skill at a fraction of the running cost.

**Many people working in the open.** Once weights are public, thousands of developers write faster runtimes, find bugs, publish evaluations and release improved versions. The tools that make a 7B model run on a laptop came largely from this crowd, and not from the companies that trained the models.

## Community Fine-Tunes

A published model is a starting point. A **fine-tune** is a copy of it that was trained a little more, on extra examples, to behave differently: to follow instructions better, to write in a particular language, to specialise in medical questions or in code. Fine-tuning a small model needs far less hardware than training one from nothing, which is why Alpaca could be made on a small budget.

Model-sharing websites now hold hundreds of thousands of such variants. Most are of little use, a few are excellent, and the practical skill is telling them apart. That comes down to reading the model card, checking the licence and testing the model against your own examples. Anyone can upload anything, so a popular name is a hint and never a guarantee.

## What the Movement Means for You

For a student or a small team, three practical consequences follow.

You can start with no budget. A capable model is a free download, and a laptop is enough to begin. You can stay in control of your data and your costs. And you can inspect and change the model, which a rented service never allows.

There are also obligations. Every downloaded model comes with a licence, and some forbid uses you might assume are fine. An open-weight model can also be misused, and its safety training can be removed by someone who fine-tunes it, so responsibility for what a local model does rests with whoever runs it.

## Five Misreadings of "Open"

**"Open-weight means open source."** It does not. Most open-weight models do not publish their training data or code, and many licences carry conditions that an open-source licence would never allow.

**"Free to download means free to use any way I like."** The licence decides. Some are permissive, some restrict large companies or certain purposes, and a few ban particular uses outright.

**"The leak is why open models exist."** The leak was a spark, but Meta's later releases were deliberate, and other labs published weights for their own reasons: attention from developers, a wider user base and a way to compete with rivals.

**"Open models have caught up completely."** On many everyday tasks the difference is small, on the hardest tasks it is not, and which is true for your work is something you measure on your own examples.

**"A popular fine-tune must be safe and good."** Download counts measure interest and not quality. Treat every unknown upload as untested until you have read its card and tried it yourself.
