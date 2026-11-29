## Source Code in a Chat Window

In spring 2023, engineers at Samsung used ChatGPT to help with their work. Reports at the time said some of them pasted internal source code and meeting notes into the chat to get a bug fixed or a summary written. It was a sensible thing to do if you only think about the task. It was a problem if you think about where the text went: it left the company's network and arrived on a computer owned by someone else. Samsung then restricted the use of such tools on company devices.

Nothing in that story is about a hacker. Nobody broke in. The data left because that is how a hosted AI service works: your words travel to the provider's machines, are processed there, and the answer travels back. Whether that is acceptable depends on what the words are, who the provider is and what you agreed to.

This one fact is the heart of the choice between a **cloud API**, where you send each request to a provider and pay for it, and **local inference**, where the model runs on your own hardware. Neither is better in every case. They differ on four things you can actually compare: privacy, cost, latency and control.

<!-- Visual: a table-style comparison with two columns, "Cloud API" and "Local inference", and four rows labelled Privacy, Cost, Latency, Control, each with a short phrase. -->

## Privacy: Where the Words Go

With a cloud API, every prompt is sent to the provider. Reputable providers publish policies about how long they keep it, whether they train on it and who can read it, and many offer stricter terms for paying business customers. But those are promises about behaviour, and your data is outside your control while they hold it.

With local inference, the prompt never leaves your machine. The question "is this even allowed?" never arises for the model itself, because there is no third party.

This matters most for data that is regulated, confidential or simply embarrassing: patient records, student marks, legal drafts, salary sheets, unreleased source code. It also matters for law. India's Digital Personal Data Protection Act, 2023 puts duties on organisations that handle people's personal data, and some sectors have their own rules about where data may be stored or processed. Where the data is processed is called **data residency**, and a model running on your own premises settles that question without any paperwork.

Local is not automatically private, though. A stolen laptop, a shared computer or a chat tool that keeps its own history file can still expose the text. Local removes one risk, the provider, and leaves the ordinary ones.

## Cost: Per Token or Per Machine

A **token** is the small piece of text a model reads or writes, usually a short word or part of a word. A hosted service normally charges per token, quoted as a price per million tokens, so a bill grows in step with use. A local model has the opposite shape: you pay for the hardware and electricity up front or monthly, and each extra question costs almost nothing.

Two cost shapes always cross somewhere. The program below finds the crossing for one made-up set of prices. The prices are assumptions chosen to show the method, not quotes from any provider; replace them with real figures before you decide anything.

```python
cloud_price_per_million = 0.60    # assumed: dollars per million tokens
local_monthly_cost = 40.0         # assumed: hardware spread over 3 years, plus power
for millions in [1, 10, 50, 100, 200]:      # million tokens used in a month
    cloud = millions * cloud_price_per_million
    cheaper = "cloud" if cloud < local_monthly_cost else "local"
    print(millions, "M tokens: cloud", cloud, "| local", local_monthly_cost, "->", cheaper)
```

Expected output:

```
1 M tokens: cloud 0.6 | local 40.0 -> cloud
10 M tokens: cloud 6.0 | local 40.0 -> cloud
50 M tokens: cloud 30.0 | local 40.0 -> cloud
100 M tokens: cloud 60.0 | local 40.0 -> local
200 M tokens: cloud 120.0 | local 40.0 -> local
```

- The two assumed numbers at the top are the entire model. Everything else is a loop over how heavily the service is used.
- `millions * cloud_price_per_million` is the cloud bill, which rises in a straight line with use.
- `local_monthly_cost` never changes, which is the key property of local hardware: the fortieth dollar buys exactly the same as the first.
- The answer flips between 50 and 100 million tokens a month. Below that, paying per token is cheaper. Above it, owning the machine wins.
- For a student who asks a few dozen questions a day, cloud is almost always cheaper. For a department that summarises thousands of documents every day, local starts to win. The method matters more than these numbers.

Two things the sum leaves out are worth naming. A local machine must be big enough for the model, which is a real cost: a bigger model needs a bigger, more expensive machine. And someone has to maintain it, which is time.

## Latency: Speed Has Two Parts

**Latency** is how long you wait. A hosted model has a delay for the network trip, but it runs on very powerful chips and generates quickly. A local model has no network trip, but it runs on smaller hardware and often generates more slowly. Which effect wins depends on the answer you are waiting for.

```python
network_round_trip = 0.4          # assumed: seconds to reach a hosted service and back
cloud_tokens_per_second = 80      # assumed speed of a large data-centre GPU
local_tokens_per_second = 20      # assumed speed of a laptop running a small model
for answer_tokens in [5, 50, 500]:
    cloud = network_round_trip + answer_tokens / cloud_tokens_per_second
    local = answer_tokens / local_tokens_per_second
    print(answer_tokens, "tokens: cloud", round(cloud, 2), "s | local", round(local, 2), "s")
```

Expected output:

```
5 tokens: cloud 0.46 s | local 0.25 s
50 tokens: cloud 1.02 s | local 2.5 s
500 tokens: cloud 6.65 s | local 25.0 s
```

- Both services are given the same work: produce an answer of 5, 50 and then 500 tokens.
- The cloud time is a fixed delay for the trip plus the generation time. The local time is only the generation time.
- For a very short answer, such as classifying a message as "spam" or "not spam", local wins even though its chip is slower, because the network trip dominates.
- For a long answer, the cloud's faster chip wins, and the gap grows with every extra token.
- So local inference is a good fit for many short, quick calls, and a poorer fit when you need long answers from a laptop quickly.

Network delay also varies. A hosted service can be slow in the evening or unreachable when the campus link drops. A local model has the same speed at 3 am as at 3 pm, and keeps working in a lab with no Internet.

## Control: Who Can Change the Answer

A hosted model is a service, and a service can change. Providers retire old model versions on published schedules, tune models behind the same name and adjust safety filters, rate limits and prices. An application you built and tested in March can behave differently in September without you touching it. That is not wrong, it is the nature of renting.

A local model is a file. The file you tested is the file you ship, byte for byte, until you choose to replace it. You can pin the exact version, run it years later, run it with no account, fine-tune it on your own data and look at how it is configured. This is called **control**, and teams building products with a fixed behaviour value it highly.

The price of control is that you now own the problems the provider used to handle: updates, hardware failures, security of the machine and the work of keeping up with newer models.

## How the Choice Is Made in Practice

Few real teams choose one side for everything. A common pattern is to use a hosted model for the hard, rare tasks that need the strongest model available, and a local model for the high-volume, private or simple ones. Some sensitive jobs, such as reading student records, are kept local by rule. Some jobs, such as a one-off research question that uses no private data, go to the cloud because it is quicker to start.

Asking four questions usually settles it. Does the data have to stay inside? Will the volume be high enough for fixed costs to win? Does the task need the very strongest model or will a small one do? Must the behaviour stay identical over time? Four answers point towards local, cloud, or a mixture.

## Five Misreadings of the Choice

**"Local is always cheaper."** It is cheaper only above a break-even volume, and the hardware must be able to run the model. At low volume, a hosted service costing a few dollars a month is hard to beat.

**"Local is always private."** It removes the provider from the picture and nothing else. A badly secured machine or a chat tool that stores history can leak just as easily.

**"Cloud models are always better."** The strongest hosted models are stronger than anything that fits on a laptop, but for narrow tasks a small local model, checked against your own examples, is often good enough. The only way to know is to test it.

**"No network means no delay."** Local removes network delay, but a laptop can generate text much more slowly than a data-centre chip, so a long answer can still take longer overall.

**"I must pick one."** Mixing is normal. The sensible question is not "cloud or local" but "which of my tasks belong where".
