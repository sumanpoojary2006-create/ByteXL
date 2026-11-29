## The Aeroplane Mode Test

Here is a test you can run on any chatbot. Switch your laptop to aeroplane mode, so that Wi-Fi and mobile data are both off, and then ask the chatbot a question. A chatbot in a web browser fails at once, because every word you type has to travel to someone else's computer and the answer has to travel back.

Now imagine a different chatbot, one that still answers with the network switched off. You type a question, the fan on your laptop spins up, and a few seconds later words start to appear, one after another. Nothing left the machine. Your question was not sent to a company, nobody stored it, and nobody can switch the service off or change its price next month.

That second chatbot is what is called **local AI**: an AI model that runs on hardware you control, such as your laptop, a desktop in your lab or a server in your own office, instead of on a provider's computers behind a web address. To understand how that is even possible, you need three ideas: what a model is, what it means to run one, and why running it can fit on an ordinary machine.

<!-- Visual: two laptops side by side; the left one sends a question out through a cloud to a distant server and receives an answer, the right one has the question and the answer both staying inside the laptop. Labels: "Hosted: question leaves the machine", "Local: question stays on the machine". -->

## A Model Is a File Full of Numbers

When people say "the model", they mean something less mysterious than it sounds. A large language model is a very large collection of numbers, saved in a file. Each number is called a **weight** (sometimes a **parameter**), and together they decide how the model turns the words you typed into the words it answers with.

You can think of the weights as the settings on an enormous mixing desk. A real model has billions of dials, and each dial is set to one number. No human set them. They were found by a long process, described in the next section, that adjusted the dials until the model got good at predicting text.

This explains the names you will see everywhere. A "7B" model has about seven billion weights. An "8B" model has about eight billion. The "B" stands for billion, and the number is a rough measure of how many dials the model has and therefore how big its file is.

The file is the whole product. There is no hidden program inside it, and there is no database of facts you could open and read. If you could look inside, you would see billions of decimal numbers and nothing that looks like English. The knowledge is spread across all of them at once.

## Training Sets the Dials, Inference Only Reads Them

Two words appear in every conversation about AI, and mixing them up causes most of the confusion.

**Training** is the process that sets the weights. The model starts with random numbers and knows nothing. It is shown huge amounts of text, makes a guess, is told how wrong the guess was, and has its weights nudged to be a little less wrong. This repeats billions of times. Training the largest models takes thousands of specialised chips running for weeks, and it is done once by the company that publishes the model.

**Inference** is what happens when you use the finished model. The weights are loaded, your text goes in, and an answer comes out. The weights are only read. Nothing about them changes when you ask a question.

The program below shrinks that difference to a size you can see. Its "model" has just two weights, `w` and `b`, and its job is to learn the rule `y = 2x + 1` from three examples.

```python
w, b = 0.0, 0.0                       # two weights that start knowing nothing
examples = [(1, 3), (2, 5), (3, 7)]   # the rule y = 2x + 1, shown as examples
for step in range(2000):              # TRAINING: many passes over the examples
    for x, y in examples:
        error = (w * x + b) - y       # how wrong is the current guess?
        w = w - 0.01 * error * x      # nudge each weight to be less wrong
        b = b - 0.01 * error
print("weights after training:", round(w, 2), round(b, 2))
print("inference for x = 10:", round(w * 10 + b, 1))   # INFERENCE: weights only read
```

Expected output:

```
weights after training: 2.0 1.0
inference for x = 10: 21.0
```

- `w, b = 0.0, 0.0` creates the two weights. Before training they are zero, so the model knows nothing.
- The `for step` loop is training. It goes over the examples 2000 times, which is why training is slow and expensive.
- `error` measures how far the model's guess is from the right answer. The two lines that follow change `w` and `b` a tiny amount in the direction that shrinks the error.
- After training, the weights have settled close to 2 and 1. Nobody typed those numbers in. The loop found them.
- The last line is inference. It never changes `w` or `b`; it only multiplies and adds. That is why asking a trained model a question is far cheaper than training it.

A real language model does exactly this, with billions of weights instead of two, and with text instead of numbers. The important consequence is that you do not need to train anything to use a model locally. You download weights somebody else already found, and you run inference.

## Why the File Size Is Simple Arithmetic

Each weight is stored as a number, and a number takes space. The space depends on its **precision**, which is how many bits are used to store it. Sixteen bits is a common size for the original model. Fewer bits per weight gives a smaller file at the cost of some accuracy, a trade that is worth understanding properly before you pick a model.

The size of the file is therefore the number of weights multiplied by the bytes each one takes. A byte is 8 bits.

```python
parameters = 7_000_000_000                       # a "7B" model
for name, bits in [("16-bit", 16), ("8-bit", 8), ("4-bit", 4)]:
    size_gb = parameters * bits / 8 / 1_000_000_000   # bits -> bytes -> gigabytes
    print(name, "->", round(size_gb, 1), "GB")
```

Expected output:

```
16-bit -> 14.0 GB
8-bit -> 7.0 GB
4-bit -> 3.5 GB
```

- `7_000_000_000` is seven billion. Python allows the underscores purely to make long numbers easier to read.
- `bits / 8` converts bits into bytes, and the final division turns bytes into gigabytes.
- The same seven billion weights take 14 GB at 16 bits and 3.5 GB at 4 bits. The model did not become smaller, each number was just stored with less detail.
- This is the first calculation you should do before downloading any model. A 14 GB file will not fit in the memory of a laptop with 8 GB of RAM, while a 3.5 GB file might.

Real files are a little larger than this simple sum, because they also store a vocabulary and some settings, but the sum lands within a few percent and is good enough to plan with.

## What Stays on Your Machine

"Local" describes where the inference happens, so it is worth being exact about what that does and does not cover.

| Item | Hosted service | Local model |
| --- | --- | --- |
| Where the weights live | On the provider's servers | On your disk |
| Where your prompt is processed | On the provider's servers | On your CPU or GPU |
| Where the answer is created | On the provider's servers | On your machine |
| What you need to answer a question | A network connection and an account | Enough memory and the model file |
| Who can change or remove the model | The provider, at any time | You, because the file is yours |
| What it costs per question | A charge per token, usually | Electricity |

There are two honest caveats. First, you still need a network once to download the weights, because the file has to come from somewhere. After that the model works offline. Second, "local" says nothing about the quality of the software around the model. A local chat program can still send usage data somewhere if it was written to, which is why a tool should be checked rather than trusted.

"Local" also does not have to mean a laptop. A rack server in a college lab, a mini PC in a shop and a phone are all local from the point of view of the people using them, because the model runs on a machine they control. What matters is who owns the hardware that sees the prompt.

## Where Local Models Run Well, and Where They Do Not

A model you run yourself is limited by your hardware. The largest models published today have hundreds of billions of weights and need several expensive data-centre GPUs just to load. You will not run those on a laptop. What you can run is the family of smaller models, from about one billion to about thirty billion weights, which have become surprisingly capable at ordinary tasks such as summarising a document, answering questions about a text, drafting an email, writing code and extracting fields from messy input.

A fair rule for a beginner is that local models are strongest on jobs that are narrow, repeated and private, and weakest on jobs that need the broadest knowledge or the longest reasoning. The only reliable way to know is to measure it on your own task instead of guessing.

## Five Misreadings of "Local AI"

**"A local model is a program I install."** The program that runs the model and the model itself are two different things. The program is small and the model is a file of several gigabytes. You can swap one model for another and keep the same program, in the same way you open different documents in one word processor.

**"Local means offline forever."** Local means the inference happens on your machine. The download is online, updates are online, and many tools can also be configured to call a hosted service. Whether yours is really offline is something you check, not something the word promises.

**"Training happens on my laptop when I chat."** It does not. Chatting is inference, and the weights do not change. If you tell a local model your name, it only remembers it for the length of the conversation, because your message is part of the text it is reading. Closing the chat does not teach it anything.

**"A bigger number of billions always means a better answer."** More weights give a model more capacity, but data quality, training method and how recent the model is matter as much. A well-trained 8B model released recently can beat a poorly trained model several times its size on a given task.

**"Free to run means free."** The model may cost nothing per question, but the hardware, the electricity and the time you spend setting it up are real costs. Whether they beat a hosted service depends on how much you use it, and that comparison is worth doing with numbers.
