## Three Students, One Model, Three Different Answers

In a college lab, three students are each told to "run Llama 3 on your laptop". The first opens a terminal and types one command. The second installs a desktop app with a chat window and a search box for models. The third writes a six-line Python script that sends a question to the model and prints what comes back.

Ask all three what they are doing and they will each say "I'm running Llama". All three are right, and yet they used three very different pieces of software, and if you compared their experience you would find different speeds, different features and different ways of failing. Comparing "Ollama versus LM Studio versus llama.cpp" without knowing what each one is leads to muddled arguments, because these names do not all describe the same kind of thing.

Local AI software is built in layers, and each tool you meet sits in one layer, or spans a few. Once you can name the layers, any new tool you come across can be placed on the map in a minute, and the reasons for its behaviour become obvious.

<!-- Visual: a five-layer stack from bottom to top: "Model file (weights)", "Inference engine", "Runner / model manager", "API server", "Front end (chat window, script, app)". Arrows labelled "loads", "calls", "serves requests", "shows to user" connect adjacent layers. -->

## The Layers, from the Bottom

**The model file.** At the bottom is the data: the weights, the vocabulary and the settings, stored in a file format. It does nothing on its own, like a song file with no player.

**The inference engine.** This is the program that actually does the calculation. It reads the weights, runs the layers and attention, manages the KV cache and produces the next-token scores. Speed depends heavily on it, because this layer decides how well the hardware is used. llama.cpp, MLX and vLLM are engines.

**The runner or model manager.** An engine knows how to run a model, but someone has to download that model, store it, decide which one is loaded in memory, unload it when it is idle, and handle many requests. The runner does that housekeeping. Ollama is the best-known example. It wraps an engine and adds model downloading, a library of named models and automatic loading.

**The API server.** To let other programs talk to the model, something must listen for requests and send back answers. This is usually a small web server on your own machine. Ollama, for instance, listens by default on port 11434. Because it is just a local web service, anything that can send a web request can use it.

**The front end.** This is what a person touches: a chat window, a command line, a notebook or a script. It turns your typing into a request and displays the reply. Open WebUI is a browser-based front end. A desktop app like LM Studio bundles a front end together with a runner and an engine.

## One Request Down the Stack

The layers meet at the API. Most local tools copy the request format that became standard with hosted services, called the **OpenAI-compatible** format, so the same client code works with many back ends. A request is a small piece of structured text, usually JSON.

```python
import json
request = {
    "model": "llama3.1:8b",                  # which model the runner should use
    "messages": [
        {"role": "user", "content": "What is a token?"},
    ],
    "temperature": 0.2,                      # low = more predictable
}
print(json.dumps(request, indent=2))
```

Expected output:

```
{
  "model": "llama3.1:8b",
  "messages": [
    {
      "role": "user",
      "content": "What is a token?"
    }
  ],
  "temperature": 0.2
}
```

- `request` is an ordinary Python dictionary, and `json.dumps` turns it into the text that travels to the server. No network is used here; the program only builds and prints the message.
- `model` names the model to load. A runner uses this name to find the right file and load it into memory if it is not there already.
- `messages` is the conversation as a list. Each message carries a `role` and some `content`. The `user` role is you asking a question. A `system` message, which sets the rules, and earlier `assistant` replies would go in the same list.
- `temperature` is the randomness setting, sent as one more field in the request.
- The shape would be nearly identical for LM Studio, for llama.cpp's server, for vLLM, and for a hosted service. This is why moving a program from one back end to another often means changing only the address and the model name.

Now the reply. The server answers with another piece of JSON, which your program unpacks.

```python
import json
reply_text = '''{"choices": [{"message": {"role": "assistant",
  "content": "A token is a small chunk of text that a model reads or writes."}}],
  "usage": {"prompt_tokens": 24, "completion_tokens": 15}}'''
reply = json.loads(reply_text)               # text -> Python dictionary
answer = reply["choices"][0]["message"]["content"]
used = reply["usage"]
print(answer)
print("tokens in:", used["prompt_tokens"], "| tokens out:", used["completion_tokens"])
```

Expected output:

```
A token is a small chunk of text that a model reads or writes.
tokens in: 24 | tokens out: 15
```

- `reply_text` is a sample of what a server sends back, written out by hand so the program can run without a network.
- `json.loads` turns the text back into a dictionary that Python can index.
- `["choices"][0]["message"]["content"]` is the path down to the answer. This route is the same in every OpenAI-compatible server.
- `usage` reports how many tokens went in and came out, the same units used for speed and memory throughout local AI.

## Why the Layers Explain the Differences

With the map in hand, several puzzles dissolve.

**Why does the same model run at different speeds in two tools?** The model file is identical, but the engine, the settings and the hardware paths differ. A tool that uses your graphics chip or Apple's Metal runs faster than one running only on the processor.

**Why can I switch front ends without losing my models?** Because the models belong to the runner and the front end only talks through the API. Open WebUI can sit on top of Ollama and show the same models as the command line.

**Why do so many tools have a similar feature list?** Many of them embed the same engine. llama.cpp, for example, runs inside or underneath a large number of apps, so a speed-up there reaches all of them.

**Why does one tool support a new model before another?** Support has to be added at the engine layer first. A new model design needs new code in the engine, and the runners and front ends above it inherit the support once it lands.

## Where Real Tools Sit

| Tool | Engine | Runner | API server | Front end |
| --- | --- | --- | --- | --- |
| llama.cpp | Yes | Basic | Yes (`llama-server`) | A simple web page |
| Ollama | Uses llama.cpp-based code | Yes | Yes | Command line |
| LM Studio | Yes (several) | Yes | Yes | Full desktop app |
| Open WebUI | No | No | Not needed | Yes, browser-based |
| vLLM | Yes | Yes | Yes | None |

Do not memorise the table. Notice that the tools overlap and that "which tool" is often really "which combination". A common stack for a student is Ollama underneath with a browser front end on top, and a common stack for a production service is vLLM with a custom application on top.

## Five Misreadings of the Stack

**"Ollama is a model."** It is a runner and server. The models it runs, such as Llama or Gemma, come from other organisations.

**"The model's speed is a property of the model alone."** Speed is set by the model, the engine, the hardware and the settings together. Change any one and the number moves.

**"A chat window means a chat server."** A front end is only the surface. The same server can be reached from a terminal, a script and a browser at once.

**"All these tools are competitors."** Some are, but many are layers that fit together. Open WebUI is built to sit on top of runners like Ollama, not to replace them.

**"Local means everything is in one program."** Several programs usually run on your machine and talk to each other through local web requests, even though no data leaves the machine.
