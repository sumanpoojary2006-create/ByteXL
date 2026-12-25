## The Model Fits, but the Conversation Does Not

A student downloads a model whose file is 5 GB and runs it on a laptop with 16 GB of memory. It loads comfortably and answers the first few questions quickly. Then the student pastes in a long report, keeps chatting for an hour, and notices that the laptop is slowing down and the fans are loud. With a still longer conversation the tool refuses to continue, or crashes with an out-of-memory error.

Nothing about the model changed. What grew was something else that lives in memory beside it, and that grows with every word of the conversation. To understand that, you need two ideas: the **context window**, which is the amount of text a model can handle at once, and the **KV cache**, which is the memory it spends to remember that text.

This topic is where the memory arithmetic of local AI really starts. The file size tells you whether a model loads. The context tells you whether it can actually do your job once it has loaded.

<!-- Visual: a memory bar for a 16 GB machine split into three segments: "Model weights (fixed)", "KV cache (grows with conversation length)" and "Everything else". A second bar below shows the same machine with a longer conversation, where the KV cache segment has grown and squeezed the free space. -->

## The Context Window: How Much Text at Once

A language model can only condition on a limited number of tokens at a time. That limit is the **context window** (or **context length**). Everything the model uses to produce its next token has to be inside it: your instructions, the earlier conversation, any document you pasted, and the reply written so far. The prompt and the reply share the same space.

Context windows have grown quickly. Llama 2 had a window of 4,096 tokens, about three thousand words. Llama 3 started at 8,192, and Llama 3.1 extended to 128,000 tokens, enough for a long novel. Tools may offer a smaller window than the model supports. Many local runtimes default to a few thousand tokens unless you ask for more, so a model that handles 128,000 tokens may still be running with 4,000 on your machine.

When a conversation grows beyond the window, something has to go. Most tools drop the oldest messages, and the model then behaves as if the beginning of the conversation never happened. This is the real reason chatbots "forget" what you said at the start of a long chat. It has nothing to do with attention span. The text is simply no longer in front of the model.

## Why a Cache Exists

Recall that to produce each new token, attention compares the newest token with all the earlier tokens, using their key and value lists. Those lists for earlier tokens never change. Computing them again for every new token would waste enormous effort, and it would make long replies far slower.

So the model computes the keys and values once, the first time each token is processed, and stores them. That store is the **KV cache**. At each step it only needs to compute the lists for the single new token, append them to the cache and look at everything stored. The cache is what turns long generation from impractical into ordinary, and the price is memory.

## Counting the Cost per Token

For every token in the context, the cache holds two lists (one key, one value) for every layer. The size of each list is the number of key-value heads times the size of each head. Multiply it out and the cost of one token is fixed by the model's shape. The program below works it out for two real models, using 16-bit numbers.

```python
def kv_bytes_per_token(layers, kv_heads, head_dim, bytes_per_number=2):
    return 2 * layers * kv_heads * head_dim * bytes_per_number    # 2 = key and value
models = [("Llama 2 7B", 32, 32, 128), ("Llama 3 8B", 32, 8, 128)]
for name, layers, kv_heads, head_dim in models:
    per_token = kv_bytes_per_token(layers, kv_heads, head_dim)
    print(name, "uses", per_token // 1024, "KiB per token")
    for context in [4096, 32768]:
        gib = per_token * context / 1024 ** 3
        print("   at", context, "tokens:", round(gib, 1), "GiB")
```

Expected output:

```
Llama 2 7B uses 512 KiB per token
   at 4096 tokens: 2.0 GiB
   at 32768 tokens: 16.0 GiB
Llama 3 8B uses 128 KiB per token
   at 4096 tokens: 0.5 GiB
   at 32768 tokens: 4.0 GiB
```

- `kv_bytes_per_token` multiplies the pieces: two lists, for every layer, for every key-value head, each as long as a head, each number taking two bytes.
- The model list gives each model's shape: its number of layers, key-value heads and head size.
- Llama 2 7B needs 512 KiB for every token it holds. A conversation of 4,096 tokens already needs 2 GiB, on top of the roughly 13 GB of its weights.
- Stretch the same design to 32,768 tokens and the cache alone would need 16 GiB. That is more than the whole of a typical laptop.
- Llama 3 8B has only 8 key-value heads, a design called **grouped-query attention**, so its cost per token is four times lower: 128 KiB. At 32,768 tokens it needs 4 GiB.
- The takeaway: the cache is not small, it is proportional to the length of the conversation, and the model's design can change it by a large factor.

## Compute Also Grows, and Faster Than Length

Memory is one cost. The arithmetic of attention is another. Each new token is compared with every token before it, so a text of n tokens needs about n times n divided by 2 comparisons in total, in every head and every layer.

```python
for n in [1000, 2000, 4000, 8000]:
    pairs = n * (n + 1) // 2         # each token looks at itself and every earlier token
    print(n, "tokens ->", pairs, "comparisons per head, per layer")
```

Expected output:

```
1000 tokens -> 500500 comparisons per head, per layer
2000 tokens -> 2001000 comparisons per head, per layer
4000 tokens -> 8002000 comparisons per head, per layer
8000 tokens -> 32004000 comparisons per head, per layer
```

- `n * (n + 1) // 2` counts every pair where a token looks back at an earlier one, or at itself.
- Each time the length doubles, the number of comparisons grows by about four.
- This is the **quadratic** growth that makes very long contexts expensive to read. It is why the wait before the first word climbs steeply for a long prompt.
- Engineers use several tricks to tame it, such as fusing the calculation so it fits in fast memory. Those make long contexts practical, but they do not repeal the basic growth.

## Making the Cache Smaller

Because the cache can dominate memory, runtimes offer ways to shrink it. **Grouped-query attention**, already built into models such as Llama 3, shares key-value heads between several query heads. **Cache quantization** stores the cached numbers in 8 or 4 bits instead of 16, cutting the cache by half or three quarters, with a small cost in quality. **Sliding windows** let some layers look back only a fixed distance. And the simplest method of all is to set a smaller context length than the maximum, which only reserves the memory you intend to use.

## A Bigger Window Is Not a Free Gain

Even where the memory exists, a very long context has a quality limit. Researchers have shown that models often use information at the very start and end of a long prompt more reliably than information buried in the middle, a finding sometimes called "lost in the middle". A model that technically accepts 128,000 tokens may still miss a fact in the centre of them.

For a local setup, a practical habit follows. Choose the smallest context that fits the job. Put the most important instructions where the model will not lose them. And when you can, select the relevant passages from a long document and send only those, which is much cheaper than sending the whole thing.

## Five Misreadings of Context

**"The context window is how much the model knows."** It is how much text the model can see at once. What it knows is stored in the weights and does not depend on the window.

**"If a model supports 128,000 tokens, my tool uses 128,000."** The tool sets the window it actually uses, often much less. Check the setting, and remember that raising it raises memory use.

**"The model forgets because it gets tired."** Old messages are cut off to make room, and the model cannot see what is not in the window. Nothing is lost inside the model itself.

**"Memory use is fixed once the model is loaded."** The weights are fixed. The cache grows with every token of conversation, so a machine that is comfortable at the start of a chat can run out later.

**"Bigger context is always better."** It costs memory and time, and quality at the far reaches of a long window is not guaranteed. Use what the task needs.
