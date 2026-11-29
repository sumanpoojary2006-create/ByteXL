## The Keyboard Suggestion You Ignore

Open a messaging app and type "Happy". Above the keyboard, three suggestions appear: "birthday", "Diwali", "new". You tap one, the phone offers three more, and you tap again. Without noticing it, you have used a next-word predictor many times a day.

A large language model is the same idea, grown enormously. Its one and only skill is this: given all the tokens so far, produce a score for every possible next token. Writing an essay, answering a question, translating a sentence and writing code are all done by repeating that single step, one token at a time. The model has no plan for the whole answer written down anywhere. It has only the text so far, and it chooses what comes next.

This topic opens that step up. It has three pieces: how scores become probabilities, how one token is chosen from them, and how the chosen token is fed back in so the process can go round again.

<!-- Visual: a loop diagram. A box "Text so far" feeds "Model" which outputs "Scores for every token", then "Pick one token", then an arrow back to "Text so far" with the new token appended. A side exit arrow labelled "end token or length limit". -->

## Scores for Every Token

After the final layer, the model produces one raw number for every token in its vocabulary. These raw scores are called **logits**. For a vocabulary of 32,000 tokens there are 32,000 logits, one per token. A logit can be any number, positive or negative, and a larger one means the model considers that token a better continuation.

Raw scores are awkward to reason about, so they are converted into probabilities with the **softmax** function. It makes every score positive by exponentiating it, then divides each by the total, so that the results are between zero and one and add up to exactly one. The result is a **probability distribution** over the whole vocabulary: "after *The capital of France is*, the token *Paris* gets 91 per cent, *a* gets 2 per cent, and so on down a very long tail."

## Temperature: How Bold Should the Choice Be?

Before softmax, many tools divide the logits by a number called the **temperature**. This single setting changes how the model behaves.

```python
import math
tokens = ["Paris", "London", "Rome", "banana"]
logits = [4.0, 2.5, 2.0, -1.0]            # raw scores for the next token
print(tokens)
for temperature in [1.0, 0.5, 2.0]:
    weights = []
    for x in logits:
        weights.append(math.exp(x / temperature))   # divide by temperature, then exponentiate
    total = sum(weights)
    probs = []
    for w in weights:
        probs.append(round(w / total, 2))           # softmax: shares that add to 1
    print("temperature", temperature, probs)
```

Expected output:

```
['Paris', 'London', 'Rome', 'banana']
temperature 1.0 [0.73, 0.16, 0.1, 0.0]
temperature 0.5 [0.94, 0.05, 0.02, 0.0]
temperature 2.0 [0.52, 0.25, 0.19, 0.04]
```

- `tokens` names the four candidates in the same order as `logits`. The model rates "Paris" highest, "banana" far lowest.
- `x / temperature` is the only place temperature appears. Dividing by a small number stretches the gaps between scores. Dividing by a large number squeezes them together.
- `print(tokens)` shows the order, so each list of probabilities below it can be read left to right against the candidates.
- At temperature 1.0 "Paris" gets 73 per cent of the probability.
- At 0.5 it gets 94 per cent. The model becomes confident and predictable.
- At 2.0 the probabilities flatten out to 52 per cent, and the unlikely options, including "banana", gain a real chance (4 per cent).
- Low temperature suits tasks with a right answer, such as extracting facts. Higher temperature suits creative writing. A temperature of zero is treated as "always take the top one".

## Choosing One Token

With a probability for every token, there are two basic ways to pick.

**Greedy decoding** always takes the highest-probability token. It is fast and repeatable: the same prompt produces the same answer every time.

**Sampling** draws a token at random, in proportion to the probabilities. "Paris" at 70 per cent is picked about seven times in ten, and the occasional lower-ranked token gets in. This is why a chatbot gives different wording each time you ask the same question.

Pure sampling can be too adventurous, since a very unlikely token can still be drawn. Two common limits guard against it. **Top-k** keeps only the k best tokens and ignores the rest. **Top-p**, also called nucleus sampling, keeps the smallest group of best tokens whose probabilities add up to p, for example 0.9. Local tools expose all of these as settings, and you will meet them again as `temperature`, `top_k` and `top_p`.

## Feeding the Answer Back In

The word *autoregressive* sounds heavy, but it describes something simple: the model's own output becomes part of its next input. After a token is chosen, it is added to the end of the text, and the whole process runs again to find the token after that.

```python
table = {
    "<start>": {"I": 0.7, "We": 0.3},
    "I": {"like": 0.6, "drink": 0.4},
    "like": {"tea": 0.5, "chai": 0.4, "<end>": 0.1},
    "tea": {"<end>": 0.8, "daily": 0.2},
}
word, sentence = "<start>", []
while word != "<end>":
    choices = table[word]                     # probabilities for the next word
    word = max(choices, key=choices.get)      # greedy: take the most likely one
    if word != "<end>":
        sentence.append(word)                 # the output becomes part of the context
    print("so far:", sentence)
```

Expected output:

```
so far: ['I']
so far: ['I', 'like']
so far: ['I', 'like', 'tea']
so far: ['I', 'like', 'tea']
```

- `table` is a stand-in for the model. For each word it lists the probabilities of what could follow. A real model computes these from billions of weights rather than reading them from a table.
- `<start>` and `<end>` are special tokens, like the ones real vocabularies use to mark the start of a reply and its finish.
- The `while` loop is the autoregressive loop. Each pass finds the best next word and adds it to `sentence`.
- The output grows by one word per pass: "I", then "I like", then "I like tea". Nothing was planned. Every choice depended only on what was already there.
- The last line repeats the one before it, because the loop prints once more on the pass where `<end>` is chosen. Nothing new is added to the sentence.
- The loop stops when `<end>` is chosen. Real systems also stop at a length limit, because a model that never picks the end token would otherwise run forever.

## Why the Loop Matters for Running Models

This loop explains several things you will observe on your own machine.

**Words appear one at a time.** The model genuinely produces them one at a time, and each needs a full pass through all the layers. Streaming text to the screen as it is generated is therefore natural, not a trick.

**Longer answers cost proportionally more time.** An answer of 500 tokens needs 500 passes. Speed is quoted in tokens per second for this reason.

**Early tokens steer everything.** If the first words of an answer head in a wrong direction, every later token is conditioned on them. The model does not go back and correct itself, since there is no backspace. This is part of why a confident wrong start can produce a whole wrong answer.

**Plausible is not the same as true.** The model picks tokens that are probable given the text so far. When it does not know a fact, it still produces the most plausible-sounding continuation. The result is called a **hallucination**: fluent text that is false. Better prompts and retrieval of real documents reduce it, but the mechanism behind it is built into next-token prediction.

## Five Misreadings of Generation

**"The model decides the whole answer, then writes it out."** There is no stored answer. Each token is chosen only after the one before it exists.

**"A different answer each time means it is guessing wildly."** Different answers come from sampling among reasonable options. Set the temperature to zero and the same prompt gives the same answer, apart from tiny numerical differences on some hardware.

**"Temperature controls how smart the model is."** It controls how much randomness goes into the choice. It cannot add knowledge the weights do not hold, and a high temperature mostly adds mistakes.

**"The model remembers our earlier chat."** It re-reads the whole conversation as input every time. The apparent memory is the earlier text being passed in again with each new message.

**"It stops when it has said enough."** It stops when it happens to choose the end token or hits a limit that you or the tool set. A wrong limit can cut an answer off in mid-sentence.
