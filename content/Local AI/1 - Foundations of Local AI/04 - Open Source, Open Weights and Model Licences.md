## The Day Before Launch

Picture a small team in Pune that has spent three months building a legal-document summariser on top of a downloaded model. The demo works. The first customer, a mid-sized law firm, is ready to sign. The night before launch, someone on the team finally opens the licence file that came with the model and reads it.

Three sentences change the plan. One says the product must display a particular credit line. One says the model's name must appear at the start of the name of anything built from it. One forbids a list of uses, and a customer's contract template turns out to brush against it. None of this is unusual. It is simply what a **licence** is: the legal permission that says what you may do with something you did not make. The team could have read it on day one, in five minutes.

This topic is about reading that permission before you build on a model. You do not need to be a lawyer to do that. You need to know the handful of licence families that cover almost every model you will download, and the few questions that separate them.

<!-- Visual: a row of four labelled boxes from most permissive to most restricted: "MIT / Apache 2.0", "Model community licence (e.g. Llama)", "Custom terms (e.g. Gemma)", "Research-only / non-commercial", with an arrow underneath labelled "more conditions". -->

## Three Words That Sound the Same

People use "open source", "open weights" and "free" as if they meant the same thing. They do not.

**Open source** has a precise meaning set by the Open Source Initiative: the software is published with its source code under a licence that lets anyone use it for any purpose, study it, change it and share it, without discrimination against people or fields of work. A licence that bans some uses cannot be called open source in this strict sense, however friendly it looks.

**Open weights** only says that the trained numbers can be downloaded. It says nothing about what you may do with them. The permission lives in the licence attached to the weights.

**Free** can mean free of charge, free of conditions, or both. A model can cost nothing to download and still come with a long list of conditions.

So the correct question is never "is this model open?" It is "what does this model's licence let me do?".

## The Permissive Licences: MIT and Apache 2.0

Two licences cover a large share of open models and are the easiest to live with.

The **MIT licence** is a few short paragraphs. It lets you use, copy, change, sell and redistribute the work, for any purpose, as long as you keep the copyright notice and the licence text with it. DeepSeek, for example, released its R1 reasoning model under MIT.

The **Apache 2.0 licence** is longer and gives the same basic freedoms: use it for any purpose, including commercially, change it, and redistribute it. It adds two useful details. It includes an explicit grant of patent rights from the people who contributed to the work, and it requires you to state what you changed. Mistral released its 7B model under Apache 2.0, and many Qwen models from Alibaba have used it too.

For a business these are the least worrying licences, because the only real duty is to keep the notices. They contain no cap on how large your company is and no list of banned uses.

## Community Licences: Free With Conditions

The best-known example is the **Llama community licence** from Meta. It lets you download, use, change and build commercial products on the model, which is generous, but it adds conditions. The details differ between Llama versions, so read the file that ships with the model you actually use, but the recurring themes are these.

A **scale clause**. If your products have more than 700 million monthly active users, you must ask Meta for a separate licence, which Meta may or may not grant. For a start-up this will probably never matter. For one of the very largest technology companies it is the point.

**Attribution and naming.** You must show that your product is built on the model, for example with a "Built with Llama" notice, and a model you fine-tune from it must carry the family name at the start of its own name.

An **acceptable use policy**. A separate document lists things you must not do with the model, such as using it to plan serious crimes or to generate certain harmful content. Breaking it can end your licence.

Google's **Gemma** models follow a similar spirit under their own Terms of Use, with a prohibited-use policy that applies to the model and to what you build from it. Other organisations publish their own custom terms. The pattern is the same: broad permission, plus a short list of conditions.

## Research-Only and Non-Commercial Licences

Some models are published for study and experiments only. A **non-commercial** licence lets you download, test and learn from the model but forbids using it in a product you sell or in work done for a paying client. The original LLaMA release in 2023 was of this kind, which is part of why the leaked copies could not legally be used in products.

This is the most common trap for students. A model that works beautifully in your final-year project may be unusable in a start-up built from that project. If the licence says "research" or "non-commercial", treat it as a learning tool, and look for a different model before you charge anyone.

## What to Check Before You Build

A short routine, done once per model, saves the night-before-launch surprise. Open the licence file on the model's download page and answer these questions in writing.

| Question | Why it matters |
| --- | --- |
| May I use it commercially? | Rules out research-only models for products |
| Is there a user or revenue cap? | Matters only at very large scale, but you should know |
| Must I show a credit or keep a notice? | A visible duty that is easy to forget |
| Must derived models carry the original name? | Affects how you name your fine-tune |
| Is there an acceptable-use list, and do I touch it? | A broken term can end the licence |
| May I use its outputs to train another model? | Some licences restrict this, and older ones did |
| May I redistribute the weights? | Needed if you ship the model inside a product |

Two further habits help. Read the licence of the exact version you download, because a family's terms can change from one release to the next. And keep a copy of the licence text next to the weights. Websites change, and being able to show which terms applied on the day you downloaded is part of doing this properly.

This is general guidance for working developers and not legal advice. For a product with real customers or real money involved, have a lawyer read the terms.

## Licence of the Model, Licence of the Data, Licence of the Code

A finished AI product usually involves three separately licensed things, and each has its own terms. The **model weights** have the licence described above. The **software** you run them with, such as an inference engine, has its own licence, and a very permissive model can sit inside a tool with different conditions. And the **data** you feed to the model, or fine-tune it on, has its own owner and its own rules.

Having the right to use a model does not give you the right to use a document you paste into it. Those are separate permissions, and mixing them up is a common source of trouble.

## Five Misreadings of Licences

**"If I can download it, I can use it."** Being able to fetch a file is a technical fact. What you may do with it is decided by the licence, and downloading without reading is how the team in Pune ended up reading it at midnight.

**"Open weights means open source."** Open source is a strict term that most model licences do not meet, because they add limits on users or uses.

**"The licence only matters if I sell something."** Some conditions apply to any use. An acceptable-use policy applies to a free personal project as much as to a paid product, and a research-only licence matters most exactly when money is about to enter.

**"A fine-tune has its own fresh licence."** A model derived from another normally stays under the original's terms, and may add a licence of its own on top. If a community fine-tune of a restricted model claims to be unrestricted, check the base model's terms before trusting it.

**"A licence is a formality."** It is a contract term. Ignoring it can end your permission to use the model and, in a serious case, expose your customer or employer to a legal claim. Five minutes of reading is cheap by comparison.
