## Waiting, Then Racing

Paste a long article into a local chatbot and press Enter. For a few seconds nothing happens. The fan speeds up, the cursor blinks, and the screen stays empty. Then words start to appear at a steady pace, one after another, until the answer is finished.

Now try the opposite. Type a one-line question and ask for a long story. The first word appears almost at once, and then the words arrive at the same steady pace for a very long time.

These two experiences look different because a single request is really made of two separate pieces of work, which behave differently and are limited by different parts of the computer. The first piece, where the model reads everything you sent, is called **prefill**. The second piece, where it writes the reply, is called **decode**. If you understand the split, you can predict where the waiting will happen before you press Enter, and you can see why trimming a prompt and shortening an answer fix different problems.

<!-- Visual: a horizontal timeline for one request. A left block labelled "Prefill: read the whole prompt at once" ends at a marker "First token appears (time to first token)". A right block made of many small equal steps labelled "Decode: one token per step" ends at "Answer finished". -->

## Prefill: Reading the Prompt All at Once

When your prompt arrives, the model already has every token of it. There is nothing to wait for, so all of them can be processed together in one big pass through the layers. A graphics chip or a modern CPU is built for exactly this kind of job: a lot of independent arithmetic that can be done at the same time. Prefill is **parallel** work.

By the end of prefill, two things have happened. The model has produced its scores for the first token of the reply. And it has saved, for every prompt token in every layer, the key and value lists that attention will need later. That saved collection is called the **KV cache**, and it turns out to matter a great deal for memory, because it grows with every token the model handles.

The time that prefill takes is the wait before anything appears. It is called the **time to first token**, often shortened to TTFT. It grows with the length of the prompt: a 100-token question prefills almost instantly, and a 20-page document may take many seconds on a laptop.

## Decode: One Token per Trip

Decode is where the autoregressive loop runs. The model produces one token, appends it, and must run again to produce the next one. The next token depends on the one just chosen, so there is nothing to do in parallel across the output. Each token needs one trip through all the layers, and the trips happen one after another.

Decode speed is what the tools report as **tokens per second**. For a given model on a given machine, it is almost constant from the first reply token to the last. That is why text streams out at a steady pace.

## Putting Numbers on the Two Phases

Here is a small model of a request. The speeds are assumptions typical of a small model on a laptop: prefill is fast per token because it runs in parallel, decode is slow per token because it cannot.

```python
prefill_speed = 400      # assumed: prompt tokens processed per second
decode_speed = 20        # assumed: reply tokens generated per second
answer_tokens = 200
for prompt_tokens in [100, 2000, 8000]:
    ttft = prompt_tokens / prefill_speed             # the wait before the first word
    streaming = answer_tokens / decode_speed         # the time spent writing the reply
    print(prompt_tokens, "prompt tokens: wait", ttft, "s, then write for", streaming, "s")
```

Expected output:

```
100 prompt tokens: wait 0.25 s, then write for 10.0 s
2000 prompt tokens: wait 5.0 s, then write for 10.0 s
8000 prompt tokens: wait 20.0 s, then write for 10.0 s
```

- The two speeds are different on purpose. Prefill handles 400 tokens a second and decode only 20.
- `ttft` divides the prompt length by the prefill speed. It is the time before the first word, and it changes with the prompt.
- `streaming` divides the reply length by the decode speed. It stays at ten seconds for a 200-token answer, whatever the prompt was.
- A short question has almost no wait. An 8,000-token document makes you wait 20 seconds before anything appears, though the reading itself was fast per token.
- The two numbers answer different complaints. "It takes ages to start" points to a long prompt or slow prefill. "It writes slowly" points to slow decode.

## Why the Phases Behave Differently

Both phases perform the same kind of calculation, so why is one so much faster per token? The answer comes down to a physical fact about computers: a chip can do arithmetic much faster than it can fetch numbers from memory.

To process a token, the machine must bring the model's weights from memory to the chip. In prefill, it fetches a weight once and uses it for every token in the prompt, which might be thousands. In decode, it fetches the same weights to serve a single token, then fetches them all again for the next one. The program below counts the arithmetic done for each byte fetched.

```python
params = 7e9                  # a 7B model
bytes_per_weight = 2          # 16-bit weights
for tokens_together in [1, 8, 512]:
    operations = 2 * params * tokens_together        # a multiply and an add per weight, per token
    bytes_fetched = params * bytes_per_weight        # every weight is fetched once
    print(tokens_together, "tokens together:", operations / bytes_fetched, "operations per byte")
```

Expected output:

```
1 tokens together: 1.0 operations per byte
8 tokens together: 8.0 operations per byte
512 tokens together: 512.0 operations per byte
```

- `tokens_together` is how many tokens share one trip through the weights. Decode is the first case, prefill of a 512-token prompt is the last.
- `operations` counts about two operations (one multiply, one add) for every weight and every token.
- `bytes_fetched` does not depend on the number of tokens, because the weights are fetched once per trip.
- With one token, the chip gets 1 operation for each byte it fetches. With 512 tokens it gets 512. Each byte brought in is put to work 512 times.
- So decode spends most of its time waiting for memory, while prefill keeps the arithmetic units busy. Decode is limited by **memory bandwidth**, and prefill by raw computing power.

This is the reason a laptop with fast memory can generate text well even if its processor is modest, and why adding more chip power helps long prompts far more than it helps the typing speed of the reply.

## What You Can Do About Each Wait

Knowing which phase is slow tells you which lever to pull.

| Complaint | Phase | Things that help |
| --- | --- | --- |
| Long pause before any text | Prefill | Shorten the prompt, drop unneeded background text, use a faster compute chip, keep a repeated prefix cached |
| Text arrives slowly | Decode | Use a smaller or more compressed model, use hardware with higher memory bandwidth |
| Long answers take forever | Decode | Ask for a shorter answer, set a lower limit on the reply length |

Many tools report both numbers. Ollama's verbose mode, for example, prints a "prompt eval rate" and an "eval rate" in tokens per second: the first describes prefill, the second describes decode. Use them to see which phase is your bottleneck, instead of guessing from the feel.

One more technique is worth knowing. If many requests begin with the same text, such as a long fixed instruction, a runtime can remember the work already done on that text and skip prefill for it next time. This is called **prompt caching**, and it turns a long fixed prompt from a repeated cost into a one-off cost.

## Five Misreadings of Speed

**"Tokens per second is the speed of the model."** It describes decode only. A model can have good decode speed and a poor time to first token, or the other way round, and both matter for how fast it feels.

**"A longer prompt makes the reply slower."** It makes the wait before the reply longer. Once decode starts, the speed is nearly unaffected, though very long contexts do slow it down a little.

**"Faster hardware speeds up both phases equally."** Prefill gains from more computing power. Decode gains mostly from memory bandwidth. Two machines can rank in opposite orders on the two phases.

**"The model reads my prompt one word at a time."** It reads the whole prompt at once in prefill. Only writing is one token at a time.

**"Streaming makes generation faster."** Streaming only shows words as they are made instead of waiting for the full answer. The total time is the same, but you see the first word sooner, which is why it feels faster.
