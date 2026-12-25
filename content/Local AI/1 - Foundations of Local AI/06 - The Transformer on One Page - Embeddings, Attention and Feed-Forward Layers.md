## Two Banks, One Word

Read these two sentences. "She sat on the bank and watched the river." "She went to the bank to withdraw some money." The word *bank* is spelled identically, yet you pictured grass and water in the first and a counter and a cashier in the second. You did it without effort, because you looked at the words around *bank* and let them settle its meaning.

A language model has to do the same thing for every word of every sentence, and the design that made this work at scale is called the **transformer**. It is the architecture behind essentially every model you will run locally. Its whole job can be stated in a sentence: take a sequence of tokens, let each token look at the others to work out what it means in context, and produce a prediction for the next token.

The full mathematics fills a textbook, but the structure fits on one page. It has four parts: an **embedding** that turns tokens into lists of numbers, **attention** that lets tokens look at each other, a **feed-forward block** that thinks about each token privately, and a stack of repeated layers that does this many times over.

<!-- Visual: a vertical stack diagram from bottom to top: "Tokens" -> "Embeddings" -> a repeated block labelled "Layer x N" containing "Attention" and "Feed-forward" with a side arrow labelled "residual stream" running past both -> "Scores for the next token". -->

## Embeddings: Turning a Token Into a Position

A token ID such as 4,172 is only a label. The number 4,172 is not "bigger" in meaning than 4,171, so the model cannot do useful arithmetic on it. The first step is to replace each ID by a long list of numbers, called its **embedding**, looked up from a table with one row per token in the vocabulary. In a 7B model, each list has 4,096 numbers.

The right way to think about an embedding is as an address on a map with thousands of directions instead of two. Tokens with related meanings end up near one another, such as "river" and "stream", or "doctor" and "nurse", and different directions come to stand for things like place, quantity or tense. Nobody assigns these positions by hand. Training pushes the table into a shape that makes next-token prediction work.

An embedding gives a word one fixed position, and that is its weakness. The embedding of *bank* is the same in both sentences above. Fixing that is the job of the next part.

## Attention: Letting Words Look at Each Other

**Attention** is how each token gathers information from the other tokens. Each token produces three lists of numbers: a **query** (what am I looking for?), a **key** (what do I contain?) and a **value** (what will I hand over if chosen?). A good picture is a library. The query is your request slip, the keys are the labels on the shelves, and the values are the books.

For one token, the model compares its query with every key, using a dot product, which is a quick measure of how well two lists of numbers point the same way. A high score means "this word is relevant to me". The scores are turned into weights that add up to one using a function called **softmax**, and the token's new representation is the weighted mix of all the values.

The program below does this for the word *bank* using two-number embeddings, with the numbers meaning "how watery" and "how monetary". The word "bank" alone sits halfway between the two.

```python
import math
bank = [0.5, 0.5]                      # "bank" alone: half water-ness, half money-ness
for name, other in [("river", [1.0, 0.0]), ("money", [0.0, 1.0])]:
    words = [other, bank]              # the neighbouring word, then the word itself
    scores = []
    for w in words:
        scores.append(bank[0] * w[0] + bank[1] * w[1])   # dot product with the query
    total = math.exp(scores[0]) + math.exp(scores[1])
    weights = [math.exp(s) / total for s in scores]      # softmax: weights add to 1
    mixed = [0.0, 0.0]
    for weight, w in zip(weights, words):
        mixed[0] += weight * w[0]
        mixed[1] += weight * w[1]
    print(name, "bank -> water", round(mixed[0], 2), "money", round(mixed[1], 2))
```

Expected output:

```
river bank -> water 0.75 money 0.25
money bank -> water 0.25 money 0.75
```

- `bank = [0.5, 0.5]` is the embedding of the ambiguous word: equally watery and monetary.
- The loop runs the same code twice, once with "river" as the neighbour and once with "money".
- `scores` holds one dot product per word. A larger score means that word matters more to *bank*.
- `weights` is the softmax of the scores, so it is a set of positive shares that add up to one.
- `mixed` is the weighted blend of the words. With "river" nearby, *bank* is pulled to the watery side (0.75 water). With "money" nearby it is pulled to the monetary side (0.75 money).
- The word *bank* now has two different meanings in two different sentences, which is exactly what a fixed embedding could not do. Real models do this in thousands of dimensions, using learned query, key and value lists.

## Many Heads, Many Questions

One round of attention can look for only one kind of relationship at a time. So a transformer runs several in parallel, each called a **head**, each with its own queries, keys and values. One head may track which noun a pronoun refers to, another may watch for the previous word, another may follow a quote or a bracket. Their outputs are joined together afterwards. This is **multi-head attention**, and the number of heads is one of the settings you will see in a model's description.

## The Feed-Forward Block: Thinking About One Token Alone

Attention moves information between tokens. The **feed-forward block**, sometimes called the MLP, then processes each token separately. It takes the token's list of numbers, expands it into a much wider list, applies a simple non-linear step, and squeezes it back. Where attention is "gather what is relevant", the feed-forward block is "now work something out with it".

Researchers believe much of the model's stored factual knowledge lives in these blocks, though that is still an active research question. What is certain is that they hold most of the weights, as the arithmetic below shows.

## A Layer, Repeated

One attention step plus one feed-forward block makes a **layer**. A model stacks the same layer design many times: around 32 layers for a 7B model and 80 or more for the largest ones. Each layer has its own separate weights.

Between layers runs the **residual stream**: a running list of numbers for each token to which every attention step and every feed-forward block adds a small correction, instead of replacing it. Think of a shared whiteboard that each layer reads, adds notes to, and passes up. Early layers tend to settle simple things such as word forms and nearby words, and later layers settle more abstract ones. After the last layer, a final step converts the whiteboard for the last token into one score for every token in the vocabulary, the starting point for choosing the next word.

## Where the Seven Billion Weights Live

The layer design lets you work out a model's size from a few settings. Here are the settings of Llama 2 7B.

```python
layers, d_model, d_ffn, vocab = 32, 4096, 11008, 32000    # Llama 2 7B settings
attention = 4 * d_model * d_model        # query, key, value and output weights
feed_forward = 3 * d_model * d_ffn       # the three weight matrices of the MLP
per_layer = attention + feed_forward
embeddings = 2 * vocab * d_model         # the input table and the output table
total = layers * per_layer + embeddings
print("weights in one layer:", per_layer // 1_000_000, "million")
print("share in feed-forward:", round(100 * feed_forward / per_layer), "%")
print("total weights:", round(total / 1e9, 2), "billion")
```

Expected output:

```
weights in one layer: 202 million
share in feed-forward: 67 %
total weights: 6.74 billion
```

- The top line holds the four settings that define the model's shape: how many layers, how wide each token's list is, how wide the feed-forward block expands to, and the vocabulary size.
- `attention` counts four square tables of weights per layer. `feed_forward` counts three wider tables.
- `embeddings` counts the table that turns IDs into lists at the bottom, and the table that turns the final list back into scores at the top.
- The total comes to about 6.74 billion. That is where the name "7B" comes from, rounded up.
- About two thirds of each layer's weights sit in the feed-forward block, so most of the model's size is "thinking space" and not "looking-at-other-words" space.
- The takeaway: a model's size is not mysterious. A handful of settings fix it, and you can predict its file size before you download it.

## Five Misreadings of the Transformer

**"The model looks up the answer in a stored table."** Nothing is looked up in a database of sentences. The weights are numbers that transform the input step by step, and the answer emerges from those transformations.

**"Attention means the model is paying attention like a person."** It is a calculation of weighted averages. It is useful to describe it as focus, but nothing is conscious about it.

**"Each layer does one named job."** Researchers can sometimes find a head that tracks something readable, but most behaviour is spread over many weights, and the neat labels are partial stories.

**"Words are processed in order, one at a time."** During reading, all the tokens of the prompt are processed together, with each looking at those before it. Only the writing of new tokens is strictly one after another.

**"More layers or heads always means a better model."** More capacity helps only if it is trained well on enough good data. Layers and width mainly decide how much memory and time the model needs.
