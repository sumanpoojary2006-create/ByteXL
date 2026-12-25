## Why a Chatbot Cannot Count the Letters in "strawberry"

In 2024 a small joke spread across the Internet. Ask a leading chatbot how many times the letter "r" appears in the word "strawberry", and it would often answer two, when the answer is three. People took this as proof that the machines were stupid. The real reason is more interesting and tells you exactly how a language model sees text.

The model never saw the word "strawberry" as a row of letters. Before your sentence reaches the model, a separate program chops it into a few chunks and replaces each chunk with a number. The word may arrive as two or three chunks, and each chunk is just an ID, like seat number 4,172. The model has no letters to count, in the same way you could not count the vowels in a word if someone handed you only its page number in a dictionary.

That chopping program is called a **tokenizer**, and each chunk it produces is a **token**. Everything a language model reads and writes is made of tokens, and almost everything about running a model locally, from how much text fits to how fast words appear, is measured in them.

<!-- Visual: the sentence "Local AI is fun" shown as text, split into coloured chunks ("Local", " AI", " is", " fun"), with each chunk mapped by an arrow to a token ID number in a row underneath. -->

## A Model Only Does Arithmetic

A neural network is made of multiplications and additions. It cannot take the letter "a" as input; it can only take numbers. So text must be turned into numbers on the way in, and numbers must be turned back into text on the way out. The tokenizer does both jobs, and it has a fixed **vocabulary**: a numbered list of every chunk the model knows. A chunk's position in the list is its **token ID**.

The key design choice is how big the chunks should be.

| Chunk size | Example for "unhappiness" | Problem |
| --- | --- | --- |
| Single characters | u, n, h, a, p, p, i, n, e, s, s | Tiny vocabulary, but 11 steps for one word, so text becomes very long to process |
| Whole words | unhappiness | Short sequences, but a vocabulary of hundreds of thousands of words, and any new or misspelt word has no entry |
| Pieces in between | un, happiness | A manageable vocabulary and short sequences, and any new word can still be built from smaller pieces |

Modern models use the third option, **subword** tokens. Common words become a single token, rare words are built from several pieces, and as a last resort any text can be spelled out letter by letter, so nothing is ever unreadable.

## Learning the Pieces: Byte-Pair Encoding

The most widely used method for choosing the pieces is **byte-pair encoding**, usually shortened to BPE. The idea is simple enough to run by hand. Start with every letter as its own piece. Find the pair of neighbouring pieces that occurs most often in a large body of text. Glue that pair into a new single piece. Repeat thousands of times.

Here is the first step on a tiny sample of words. The loop counts every pair of neighbouring letters.

```python
words = ["low", "low", "lower", "lowest", "newest", "newest"]
counts = {}
for word in words:
    for i in range(len(word) - 1):
        pair = word[i] + word[i + 1]               # two neighbouring letters
        counts[pair] = counts.get(pair, 0) + 1
ranked = sorted(counts, key=counts.get, reverse=True)
for pair in ranked[:4]:
    print(pair, counts[pair])
```

Expected output:

```
lo 4
ow 4
we 4
es 3
```

- `counts` is a dictionary that remembers how many times each pair was seen.
- The two loops walk along every word and look at each letter together with the one after it.
- `counts.get(pair, 0) + 1` adds one to the pair's count, starting from zero if it is new.
- `sorted(..., reverse=True)` puts the most frequent pairs first, and `ranked[:4]` keeps the top four.
- `lo`, `ow` and `we` tie at 4 occurrences, and `es` follows with 3. They rise to the top because they sit inside the common words "low", "lower", "lowest" and "newest". BPE would glue the first of the tied pairs, `lo`, into a single piece, then repeat the count with that new piece included.

After thousands of rounds, the frequent chunks of a language, such as " the", "ing" and "tion", have become single tokens. The list of merges, in the order they were learned, is the heart of the tokenizer.

## Using the Pieces on a New Word

Once the merge list exists, turning text into tokens means replaying the merges in order. Below, a tokenizer that learned four merges is asked to handle a word it has never seen.

```python
merges = [("l", "o"), ("lo", "w"), ("e", "s"), ("es", "t")]   # learned in training
def tokenize(word):
    pieces = list(word)                      # start from single letters
    for left, right in merges:               # apply the rules in the order learned
        i = 0
        while i < len(pieces) - 1:
            if pieces[i] == left and pieces[i + 1] == right:
                pieces[i:i + 2] = [left + right]     # glue the pair into one piece
            else:
                i += 1
    return pieces
for word in ["lowest", "newest", "slowest"]:
    print(word, "->", tokenize(word))
```

Expected output:

```
lowest -> ['low', 'est']
newest -> ['n', 'e', 'w', 'est']
slowest -> ['s', 'low', 'est']
```

- `merges` is the rule book. Each rule says "if you see these two pieces side by side, glue them".
- `tokenize` starts with the word broken into letters and applies the rules one at a time, in order.
- `lowest` becomes `low` and `est`: two tokens instead of six letters.
- `slowest` was never in the training words, yet it is handled. The `s` stays alone, and the rest of the word is built from known pieces. That is what a subword vocabulary is for.
- A real tokenizer works on bytes rather than letters and has tens of thousands of rules, but the replay loop is the same idea.

## IDs, Vocabulary Size and Special Tokens

Each final piece has a place in the vocabulary, and that place is its token ID. The size of the vocabulary differs between model families. GPT-2 used about 50,000 pieces. Llama 2 used 32,000. Llama 3 moved to about 128,000, which lets it cover more languages and more common phrases with single tokens.

Vocabularies also hold **special tokens**, which are not text but markers. One marks the end of an answer, so the model can say "I am finished". Others mark where a system instruction, a user message or an assistant reply begins, which is how a chat is turned into one long sequence of tokens. When a local tool asks for a "chat template", it means the exact arrangement of these markers a particular model was trained with. The wrong template makes a good model behave badly.

## How Many Tokens Is My Text?

For ordinary English, a token is about four characters, or roughly three quarters of a word. A page of 500 words is therefore close to 650 to 700 tokens. That is only an average, and it moves with the content. Code, numbers, unusual names and punctuation-heavy text split into more tokens per word than plain prose.

Models measure everything in tokens, so this ratio drives real limits: how much fits in the context window, how long an answer takes at a given tokens-per-second speed, and what a hosted service charges.

## Not All Languages Pay the Same

Tokenizers are trained on text, and most of that text has historically been English. A vocabulary built mostly from English has large chunks for English words and only small chunks for other scripts. The extra cost begins at the byte level, as the short program below shows.

```python
for text in ["hello", "नमस्ते"]:
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))      # how many bytes the text really occupies
    print(text, "| characters:", n_chars, "| bytes:", n_bytes)
```

Expected output:

```
hello | characters: 5 | bytes: 5
नमस्ते | characters: 6 | bytes: 18
```

- `len(text)` counts characters and `len(text.encode("utf-8"))` counts the bytes that store them.
- English letters take one byte each. The Hindi word has six characters but takes 18 bytes, because each Devanagari character needs three.
- A tokenizer starts from bytes, so text that needs more bytes begins with a disadvantage, and if the vocabulary has few merged pieces for that script, it ends up as many small tokens.
- In practice, the same sentence in Hindi, Tamil or Bengali can cost noticeably more tokens than its English translation, which means it fills the context window faster and costs more on a per-token service. Newer, larger vocabularies narrow the gap, but they have not removed it.

This is a practical point for students building tools for Indian users. When you test a model, try your own language and measure the token count, because the English figures may not apply.

## Five Misreadings of Tokens

**"A token is a word."** Often it is part of a word, sometimes it is a whole word with a leading space, and sometimes it is a single punctuation mark. Counting words gives an estimate, never the exact figure.

**"The model reads letters, so it can spell."** It reads token IDs. Letter-level tasks such as counting characters, reversing a word or finding rhymes are harder for it than they look, which is the whole strawberry story.

**"Every model uses the same tokens."** Each model family has its own tokenizer and vocabulary. The same sentence has a different token count in different models, and you must use the right tokenizer for the model you are running.

**"Tokens are chosen by hand."** The merge rules are learned from data by counting, as in the first program above. People choose the vocabulary size and the training text, not the individual pieces.

**"The tokenizer is part of the intelligence."** It is a fixed, simple lookup step before and after the network. It affects cost and some failure modes, but it holds no knowledge. The reasoning is done by the weights.
