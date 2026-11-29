# Unit 3: Getting Started with the OpenAI Agents SDK

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 3.1
Topic: Introduction to OpenAI Agents SDK

In the Agents SDK, what does the Runner do?

A. Stores the agent's instructions and tool list so they can be reused across projects
B. Fine-tunes the chosen model on the examples given in the agent's instructions
C. Runs the agent loop, calling tools when asked, until there is a final answer
D. Hosts the agent as a web service so that other programs can call it

Answer: C

Explanation: The Runner executes the loop that turns an Agent description into actual model calls, tool runs and handoffs.

### SDK - MCQ - 3.2
Topic: Introduction to OpenAI Agents SDK

Which of these is NOT one of the SDK's core building blocks?

A. Vector database, which is not one of the SDK's core pieces
B. Agent, which describes the model, instructions and tools
C. Tool, a function the model can ask the program to run
D. Handoff, which passes control from one agent to another

Answer: A

Explanation: The core building blocks are agents, tools, handoffs, guardrails, sessions and tracing; a vector database is a separate component.

<!-- review: only 66% of this question's key terms appear in the unit's lessons -->

### SDK - MCQ - 3.3
Topic: Introduction to OpenAI Agents SDK

A team writes its own loop with the Responses API instead of using the SDK. What do they mainly lose?

A. Access to OpenAI's models, which are only available through the SDK
B. The ability to let the model call functions during a conversation
C. Ready-made handling of tool calls, handoffs, guardrails and tracing
D. Support for writing the application in Python rather than JavaScript

Answer: C

Explanation: The raw API can call models and tools, but the SDK provides the loop, handoffs, guardrails and tracing so you don't rebuild them.

### SDK - MCQ - 3.4
Topic: Using Other Model Providers and Low-Cost Options

Which feature lets one agent pass a conversation to a more specialised agent?

A. Guardrail
B. Session
C. Trace
D. Handoff

Answer: D

Explanation: A handoff transfers control of the conversation to another agent.

### SDK - MCQ - 3.5
Topic: Introduction to OpenAI Agents SDK

Which SDK feature records every model call and tool call in a run so you can inspect it later?

A. Sessions, which store the conversation between runs
B. Tracing, which records each model and tool call made
C. Guardrails, which check inputs and outputs for safety
D. Handoffs, which pass work from one agent to another

Answer: B

Explanation: Tracing records the steps of each run for debugging and monitoring.

### SDK - MCQ - 3.6
Topic: Reading Basic Results and Handling Setup Errors

Why do type hints matter more than usual when writing tools for the Agents SDK?

A. They make Python code run noticeably faster when tools are called
B. The SDK reads them to build the tool's input schema for the model
C. Python refuses to run a decorated function that has no type hints
D. They hide the function's internal details from the model for safety

Answer: B

Explanation: The SDK turns a function's type hints into a JSON schema describing the tool's parameters.

### SDK - MCQ - 3.7
Topic: Python Essentials for the Agents SDK

What does `await` do inside an async function?

A. Stops the whole program, including other tasks, until the result arrives
B. Runs the awaited function in a separate operating-system process
C. Pauses this coroutine while it waits, letting other work run meanwhile
D. Converts the async function into an ordinary synchronous function

Answer: C

Explanation: Await pauses only the current coroutine, so the event loop can run other tasks meanwhile.

### SDK - MCQ - 3.8
Topic: Python Essentials for the Agents SDK

Three coroutines each wait about 2 seconds on a network call. Roughly how long does `asyncio.gather` on all three take?

A. About 6 seconds, because each wait still happens one after another
B. Almost no time, because gather skips the waiting entirely
C. About 4 seconds, because only two can run at the same time
D. About 2 seconds, because the waits overlap and run at the same time

Answer: D

Explanation: The waits overlap, so the total is close to the longest single wait.

### SDK - MCQ - 3.9
Topic: Python Essentials for the Agents SDK

What does a Pydantic model add over a plain dictionary?

A. Much faster lookups than a dictionary when there are many keys
B. Automatic saving of every object to a database when it is created
C. Declared fields with types that are checked when data is loaded
D. Built-in encryption so that the data can't be read by the model

Answer: C

Explanation: Pydantic validates data against declared fields and types, rejecting data with the wrong shape.

### SDK - MCQ - 3.10
Topic: Python Essentials for the Agents SDK

Which call turns a JSON string from a model into a Python dictionary?

A. json.dumps(text), which turns Python data into JSON text
B. dict(text), which converts any string into a dictionary
C. str(text), which turns the value into plain readable text
D. json.loads(text), which parses a JSON string into a dictionary

Answer: D

Explanation: json.loads parses a JSON string; json.dumps does the opposite.

### SDK - MCQ - 3.11
Topic: Environment Setup and Your First Agent

Why is it good practice to create a virtual environment for an agent project?

A. It keeps each project's packages and their versions separate
B. It makes the model's responses arrive faster during development
C. It is the only supported way to install the Agents SDK with pip
D. It stops Python from reading the API key from the system settings

Answer: A

Explanation: A virtual environment isolates dependencies so projects don't break each other.

### SDK - MCQ - 3.12
Topic: Environment Setup and Your First Agent

Where should the OpenAI API key live in a project?

A. Typed directly into the Python file so that it is always available
B. In the agent's instructions, so the model knows which account to use
C. In the project's README file, so that every teammate can find it easily
D. In an environment variable, often loaded from an uncommitted .env file

Answer: D

Explanation: Keys belong in environment variables or an uncommitted .env file, never in code or shared files.

### SDK - MCQ - 3.13
Topic: Environment Setup and Your First Agent

A student commits their .env file to a public GitHub repository. What should they do first?

A. Delete the repository and carry on using the key
B. Rename the file to env.txt
C. Add a comment asking people not to use it
D. Revoke the key and create a new one

Answer: D

Explanation: Once a key is public it must be treated as compromised and revoked; deleting files doesn't undo exposure.

### SDK - MCQ - 3.14
Topic: Introduction to OpenAI Agents SDK

Why pin the SDK version, as in `openai-agents==0.24.0`?

A. Newer versions of the SDK are charged at a higher price per token
B. Pinning a version makes pip download and install packages much faster
C. So the code behaves the same even after the SDK releases new versions
D. Packages installed without a version number can't be imported at all

Answer: C

Explanation: Pinning makes installs reproducible, protecting you from breaking changes in later releases.

### SDK - MCQ - 3.15
Topic: Environment Setup and Your First Agent

What is the package name you install with pip to get the Agents SDK?

A. agents, the same name used in the import statement
B. openai-sdk, the general OpenAI client package
C. openai-agents, the package named for the Agents SDK
D. agent-runner, the package that contains the Runner

Answer: C

Explanation: The package is installed as openai-agents and imported as agents.

### SDK - MCQ - 3.16
Topic: Building a Basic Agent Loop in Python

In a hand-written Responses API loop, what tells you the model wants a tool to run?

A. A function_call output item with a name, arguments and call_id
B. The output text contains a sentence asking your code to please run a tool
C. The HTTP status code of the response changes from 200 to 300
D. The model stops responding until the tool has finished running

Answer: A

Explanation: The model returns a function_call item; your code runs the function and sends back a function_call_output.

### SDK - MCQ - 3.17
Topic: Building a Basic Agent Loop in Python

Why must the tool result sent back to the model include the call_id?

A. The API uses it to bill each tool call to the correct project
B. So the model can match each result to the call that asked for it
C. The API rejects any message that is shorter than a fixed length
D. It encrypts the tool result so that only the model can read it

Answer: B

Explanation: The call_id links a function_call_output to its function_call, which matters when several calls happen.

### SDK - MCQ - 3.18
Topic: Reading Basic Results and Handling Setup Errors

When does a hand-written agent loop normally stop?

A. After exactly one model call, whatever the model returns
B. As soon as any tool returns an error message of any kind
C. When a reply has no tool calls, or when a limit is hit
D. When the user closes the browser window or the terminal

Answer: C

Explanation: A reply without tool calls is the final answer; a turn limit prevents endless loops.

### SDK - MCQ - 3.19
Topic: Introduction to OpenAI Agents SDK

What does `@function_tool` do in the SDK?

A. Turns a function into a tool from its name, docstring and hints
B. Uploads the function to OpenAI's servers so it runs in the cloud
C. Makes the function asynchronous so that it can be awaited by the Runner
D. Hides the function from the agent so that it can't be called by mistake

Answer: A

Explanation: The decorator builds the tool's name, description and parameter schema from the function.

### SDK - MCQ - 3.20
Topic: Introduction to OpenAI Agents SDK

Compared with a hand-written loop, the SDK version of the same agent mainly saves you from writing:

A. The tool functions themselves, which the SDK writes automatically from the docstrings
B. The agent's instructions, which the SDK generates from the agent's name
C. The user's question, which the SDK fills in from previous conversations
D. The loop that parses tool calls, runs them and sends the results back

Answer: D

Explanation: You still write tools and instructions; the SDK supplies the loop.

### SDK - MCQ - 3.21
Topic: Introduction to OpenAI Agents SDK

What is `handoff_description` used for?

A. The agent's main instructions, sent to the model on every turn
B. A short summary other agents read when deciding to hand off
C. The error message shown to the user when the agent fails
D. The name of the model this agent uses when it is handed a task

Answer: B

Explanation: It tells routing agents what this agent is good at.

### SDK - MCQ - 3.22
Topic: Creating and Configuring Agents

What does `agent.clone(...)` give you?

A. A second API key that the copied agent uses for billing purposes
B. A trace of the agent's last run that can be replayed step by step
C. A copy of the agent with only the settings you name changed
D. A faster version of the same model that answers with fewer tokens

Answer: C

Explanation: clone copies an agent and lets you override chosen fields, useful for variants.

### SDK - MCQ - 3.23
Topic: Writing Effective Agent Instructions

A college wants one agent to answer fee questions and another for hostel complaints. The better design is usually:

A. One agent with every tool and very long instructions
B. No agents, only a fixed if-else script for everything
C. One separate agent created for every single student
D. Separate agents with focused instructions and tools

Answer: D

Explanation: Focused agents are easier to instruct, test and debug than one overloaded agent.

### SDK - MCQ - 3.24
Topic: Python Essentials for the Agents SDK

Which Agent setting makes the final output a validated object instead of plain text?

A. instructions
B. output_type
C. handoffs
D. name

Answer: B

Explanation: output_type tells the SDK what type the final output must be, such as a Pydantic model.

### SDK - MCQ - 3.25
Topic: Introduction to OpenAI Agents SDK

If you don't set `model` on an Agent, what happens?

A. The SDK uses its default model
B. The run fails immediately
C. The agent uses no model and returns empty text
D. It picks a random provider

Answer: A

Explanation: Without a model setting, the SDK falls back to its configured default model.

### SDK - MCQ - 3.26
Topic: Writing Effective Agent Instructions

Which instruction is the most effective?

A. Be helpful, friendly and accurate in every answer you give.
B. Don't make any mistakes, and check your work carefully before replying.
C. Try your very best with every fee question that a student asks you.
D. Call get_fee_balance and quote the exact amount it returns.

Answer: D

Explanation: Specific instructions say exactly what to do and when, leaving little to guess.

### SDK - MCQ - 3.27
Topic: Writing Effective Agent Instructions

Why pair a negative instruction like 'Never reveal another student's details' with what to do instead?

A. Models ignore negative instructions, so they must be rewritten positively
B. It gives the model a clear path to follow when the situation arises
C. It makes the instructions shorter, which saves tokens on every turn
D. Models only read sentences that tell them what they are allowed to do

Answer: B

Explanation: A model with an alternative behaviour handles the forbidden case gracefully instead of improvising.

### SDK - MCQ - 3.28
Topic: Creating and Configuring Agents

All examples in an agent's instructions are about hostel fees. What risk does this create?

A. The agent becomes slower, because examples take longer to process
B. The model will ignore all examples that share the same topic
C. It may over-focus on hostel fees, since models copy examples
D. Hostel fee amounts will be calculated incorrectly by the tools

Answer: C

Explanation: Models imitate examples, so examples should be varied.

### SDK - MCQ - 3.29
Topic: Writing Effective Agent Instructions

An agent keeps quoting outdated fee amounts. Which part of the instructions most likely needs fixing?

A. Tool guidance, so it always calls the fee tool before answering
B. Role, because the agent doesn't know which college it works for
C. Output format, because amounts should be written in rupees
D. The agent's name, which should mention fees more clearly

Answer: A

Explanation: Wrong amounts point to missing guidance about using the tool rather than memory.

### SDK - MCQ - 3.30
Topic: Writing Effective Agent Instructions

What is the best way to improve instructions over time?

A. Rewrite all of the instructions from scratch whenever one answer is wrong
B. Rerun a fixed test set after each single change and compare the results
C. Put every important rule in capital letters so the model notices it
D. Make the instructions as short as possible so the model reads all of them

Answer: B

Explanation: A saved test set and single changes show which edit actually helped.

### SDK - MCQ - 3.31
Topic: Model Selection and Configuration

On a reasoning model, which setting usually has the biggest effect on depth of thinking, speed and cost?

A. temperature
B. verbosity
C. parallel_tool_calls
D. reasoning effort

Answer: D

Explanation: Reasoning effort controls how long the model thinks, which drives time and tokens.

### SDK - MCQ - 3.32
Topic: Model Selection and Configuration

An agent labels thousands of support messages a day into four categories. Which configuration fits best?

A. A large model with high reasoning effort and a large max_tokens
B. A large model with minimal effort and no limit on output tokens
C. Any model, as long as the temperature is set as high as possible
D. A small model with minimal effort and a small max_tokens limit

Answer: D

Explanation: Simple high-volume classification needs speed and low cost more than deep reasoning.

### SDK - MCQ - 3.33
Topic: Reading Basic Results and Handling Setup Errors

An agent worked with one model but errors after switching models, naming 'temperature' as unsupported. Most likely cause?

A. The API key expired at the same moment the model was changed
B. The instructions became too long for the new model's context window
C. The new model doesn't accept that setting, so the call is rejected
D. The tool has a bug that only appears with the new model

Answer: C

Explanation: Many reasoning models reject sampling settings like temperature.

### SDK - MCQ - 3.34
Topic: Building a Basic Agent Loop in Python

What does `max_tokens` limit?

A. The total length of the instructions and examples sent to the model
B. The number of output tokens the model may produce in one call
C. The number of tools an agent is allowed to have at the same time
D. The number of turns the whole run may take before it is stopped

Answer: B

Explanation: max_tokens caps output tokens per call, including reasoning tokens on reasoning models.

### SDK - MCQ - 3.35
Topic: Writing Effective Agent Instructions

A system uses a small model for a front-desk sorter and a large model for a specialist. Why?

A. The SDK requires every multi-agent system to use two different models
B. Each agent gets the cheapest model that still does its job well
C. Large models are unable to sort messages into simple categories
D. Small models are unable to call tools, so they can only sort

Answer: B

Explanation: Matching model size to task keeps quality where needed and cost low elsewhere.

### SDK - MCQ - 3.36
Topic: Using Other Model Providers and Low-Cost Options

How do you point an agent at Gemini through LiteLLM?

A. model="litellm/gemini/gemini-2.5-flash", with the extra and key set
B. model="gemini-2.5-flash", with no other installation or setup needed
C. Rename the OPENAI_API_KEY variable to GEMINI_API_KEY and keep the model
D. It can't be done, because the Agents SDK only supports OpenAI models

Answer: A

Explanation: The litellm/ prefix routes through LiteLLM to the named provider and model.

### SDK - MCQ - 3.37
Topic: Using Other Model Providers and Low-Cost Options

Why call `set_tracing_disabled(True)` when using a local Ollama model without an OpenAI key?

A. Local models can't be traced, so the SDK crashes if tracing is on
B. Turning tracing off makes the local model answer much faster
C. It turns off tool calls, which local models don't support anyway
D. Traces upload to OpenAI by default, which needs an OpenAI key

Answer: D

Explanation: Tracing exports to OpenAI by default; without a key you turn it off or use another processor.

### SDK - MCQ - 3.38
Topic: Using Other Model Providers and Low-Cost Options

A research agent relies on OpenAI's hosted web search tool. What happens if you switch it to a local model?

A. Hosted tools run on OpenAI's servers, so they stop working
B. It works exactly the same, because tools are part of the SDK
C. It becomes faster and cheaper with no other changes needed
D. The search results improve, because the model is on your machine

Answer: A

Explanation: Hosted tools are only available with OpenAI models.

### SDK - MCQ - 3.39
Topic: Using Other Model Providers and Low-Cost Options

Which option is best for an automated test that must behave identically on every run and cost nothing?

A. A mock model with scripted replies, free and repeatable
B. A large reasoning model with the effort set as high as possible
C. A model from another provider accessed through LiteLLM
D. Any real model with the temperature set to a high value

Answer: A

Explanation: Mock models give fixed, free, repeatable behaviour.

### SDK - MCQ - 3.40
Topic: Model Selection and Configuration

For an agent that makes many model calls per request, what is often the biggest driver of cost?

A. The length of the agent's name and handoff description
B. How many model calls each task needs, since each call is billed
C. The version of Python used to run the agent on your computer
D. The number of import statements at the top of the script

Answer: B

Explanation: Each request can lead to several calls, and each call resends context.

### SDK - MCQ - 3.41
Topic: Running Agents

Which run method blocks like an ordinary function call until the result is ready?

A. Runner.run
B. Runner.run_sync
C. Runner.run_streamed
D. Agent.start

Answer: B

Explanation: run_sync waits for the whole run and returns the result directly.

### SDK - MCQ - 3.42
Topic: Running Agents

A student calls Runner.run_sync inside a Jupyter notebook and gets an event loop error. What should they use?

A. Runner.run_sync with more turns
B. A different model
C. await Runner.run(...)
D. asyncio.run inside the cell

Answer: C

Explanation: Notebooks already run an event loop, so the async method must be awaited.

### SDK - MCQ - 3.43
Topic: Running Agents

Which method suits a chat interface that shows the answer word by word?

A. Runner.run_streamed
B. Runner.run_sync
C. Runner.run with max_turns=1
D. agent.clone

Answer: A

Explanation: run_streamed delivers events, including text pieces, as the run progresses.

### SDK - MCQ - 3.44
Topic: Introduction to OpenAI Agents SDK

A run calls one tool and then answers. How many turns does it use?

A. One
B. Two
C. Three
D. Zero

Answer: B

Explanation: Each model call is a turn: one to request the tool, one to answer.

### SDK - MCQ - 3.45
Topic: Running Agents

Why do web servers usually use `await Runner.run` rather than `run_sync`?

A. A server must not block while one run waits for the model
B. run_sync can't call tools, so servers must use the async method
C. Runner.run automatically switches to a cheaper model for servers
D. run_sync only works on Windows, and most servers run Linux

Answer: A

Explanation: Async runs let the server keep serving others while waiting for the model.

### SDK - MCQ - 3.46
Topic: Reading Basic Results and Handling Setup Errors

Which attribute holds the agent's answer on a RunResult?

A. result.text, a plain string version of the answer
B. result.final_output, the agent's final answer
C. result.answer, which holds the parsed reply
D. result.output_text, the raw text from the model

Answer: B

Explanation: final_output holds the final answer, as text or as the requested output_type.

### SDK - MCQ - 3.47
Topic: Reading Basic Results and Handling Setup Errors

A run fails with RateLimitError 429 mentioning 'insufficient_quota'. What fixes it?

A. Retrying the same request in a loop until it eventually succeeds
B. Changing the agent's name so the request counts as a new one
C. Adding credit or raising the spending limit on the account
D. Switching to Runner.run_streamed, which uses less of the quota

Answer: C

Explanation: Quota errors are about billing; retries won't help until it is fixed.

### SDK - MCQ - 3.48
Topic: Reading Basic Results and Handling Setup Errors

A run fails with RateLimitError 429 'Rate limit reached for requests per min'. What is a sensible response?

A. Wait briefly and retry, or slow down the requests you send
B. Add more credit to the account immediately and then rerun
C. Delete the API key and create a brand new one right away
D. Raise max_turns so the run has more time to finish

Answer: A

Explanation: Per-minute rate limits are temporary; backing off and retrying works.

### SDK - MCQ - 3.49
Topic: Running Agents

You forget `await` before `Runner.run(agent, text)`. What happens?

A. The agent runs normally, because Python adds await automatically
B. The run finishes faster, because it skips waiting for the model
C. Python raises an AuthenticationError about the API key
D. You get a coroutine back and the agent never actually runs

Answer: D

Explanation: Without await the coroutine is created but never executed, and Python warns it was never awaited.

### SDK - MCQ - 3.50
Topic: Reading Basic Results and Handling Setup Errors

Which part of a RunResult would you pass to the next run to continue a conversation?

A. result.to_input_list()
B. result.last_agent
C. result.final_output only
D. result.raw_responses

Answer: A

Explanation: to_input_list combines the original input and new items in a form the next run accepts.
