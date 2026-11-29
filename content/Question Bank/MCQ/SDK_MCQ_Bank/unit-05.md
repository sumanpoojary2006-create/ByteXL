# Unit 5: Structured Outputs and Run Control

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 5.1
Topic: Structured Agent Outputs

What does setting output_type=Complaint (a Pydantic model) on an agent do?

A. It makes the agent's reply sound more formal and structured for the user
B. It makes final_output a validated Complaint object instead of text
C. It forces the agent to call a tool named Complaint before replying
D. It stores every complaint in a database automatically after each run

Answer: B

Explanation: The SDK sends the schema to the model and parses and validates the reply into the type.

### SDK - MCQ - 5.2
Topic: Configuring Agent Runs

An agent with an output_type also has tools. When does the output type apply?

A. Only to the final answer of the run
B. To every tool call's arguments during the run
C. To the user's input message
D. Only when no tools are called

Answer: A

Explanation: Tools are called as usual; the output type governs the final output.

### SDK - MCQ - 5.3
Topic: Structured Agent Outputs

Why is Literal["electrical", "plumbing", ...] better than str for a category field?

A. It produces shorter JSON, which saves a few output tokens
B. It lets the model invent new categories when needed
C. It is required by the SDK for every text field in a schema
D. The model can only choose from the listed values

Answer: D

Explanation: A Literal restricts the field to fixed values, so code doesn't handle endless variants.

### SDK - MCQ - 5.4
Topic: Structured Agent Outputs

Which agent most needs a structured output?

A. A chat tutor explaining recursion to a first-year student
B. An agent that creates ticket records in a database
C. An agent drafting a reply email for a teacher
D. A storytelling agent for a children's app

Answer: B

Explanation: When code consumes the result, fixed fields make it reliable.

### SDK - MCQ - 5.5
Topic: Structured Agent Outputs

Which of these is a valid, simple output_type?

A. bool
B. "bool" written as a string
C. print
D. None of these; only Pydantic models work

Answer: A

Explanation: Simple Python types such as bool, int and list[str] are accepted.

### SDK - MCQ - 5.6
Topic: Structured Agent Outputs

In strict mode, how should a field that may be missing on a receipt be declared?

A. As str | None, with a description saying when to use null
B. Leave the field out of the Pydantic model entirely, so it is never sent
C. As str, and let the model guess a value
D. As dict[str, str] for flexibility

Answer: A

Explanation: Every field must be present; allowing null gives the model an honest option.

### SDK - MCQ - 5.7
Topic: Designing and Validating Output Schemas

A receipt schema requires gstin: str with no null option. What risk does this create?

A. The SDK refuses to run at all with that kind of schema in place
B. The model may invent a GST number for receipts without one
C. The receipt total will be computed wrongly
D. Pydantic will round the GST number

Answer: B

Explanation: Forcing a value pushes the model to fabricate one.

### SDK - MCQ - 5.8
Topic: Structured Agent Outputs

What happens when the model's output can't be parsed or validated against the output type?

A. The SDK silently returns the raw text as final_output
B. The run raises ModelBehaviorError
C. The SDK fixes the JSON automatically and continues
D. The run returns None

Answer: B

Explanation: Invalid structured output raises ModelBehaviorError, which your code should handle.

### SDK - MCQ - 5.9
Topic: Designing and Validating Output Schemas

Schema validation confirms each value's type and range. What does it NOT check?

A. That a quantity is an integer
B. That payment_method is one of the allowed values
C. That the line items add up to the stated total
D. That a price is not negative

Answer: C

Explanation: Cross-field business rules belong in your own code after validation.

### SDK - MCQ - 5.10
Topic: Designing and Validating Output Schemas

You need an output field like dict[str, int] with arbitrary keys. What does the SDK say?

A. It works normally in strict mode, with no changes needed at all
B. Strict mode can't express it; redesign it, or wrap it with strict_json_schema=False
C. The SDK converts it to a plain string automatically, which then works exactly the same way
D. It is allowed only for reasoning models

Answer: B

Explanation: Arbitrary-key dicts aren't strict-compatible; a list of named objects is usually better.

### SDK - MCQ - 5.11
Topic: Multimodal Inputs - Images and Files

How is a local image usually sent to a model in an input item?

A. As a file path such as C:/photos/receipt.jpg on the user's computer
B. As a Python file object
C. As a data URL with base64-encoded bytes, or an https URL
D. By pasting the image into the instructions

Answer: C

Explanation: Images are sent as data URLs or public URLs in an input_image part.

### SDK - MCQ - 5.12
Topic: Multimodal Inputs - Images and Files

Which content part type carries a PDF?

A. input_text
B. input_image
C. input_pdf
D. input_file

Answer: D

Explanation: PDFs and other documents use input_file with file_data, file_id or file_url.

### SDK - MCQ - 5.13
Topic: Multimodal Inputs - Images and Files

Which image detail setting suits 'Is this parcel photo showing damage?'

A. high, because every image needs maximum detail
B. none, because images can't be judged
C. low, because an overall impression is enough
D. auto is never allowed

Answer: C

Explanation: Low detail is cheaper and fine for whole-image questions.

### SDK - MCQ - 5.14
Topic: Multimodal Inputs - Images and Files

A 20-turn conversation includes a large photo in the first message. What is the cost concern?

A. Images become free after the first turn because they are cached
B. The image is deleted after one turn
C. Photos reduce the cost of later turns
D. The image's tokens are resent on every later turn

Answer: D

Explanation: Everything in history, including images, is resent with each call.

### SDK - MCQ - 5.15
Topic: Designing and Validating Output Schemas

What is the safest way to handle receipts where the model can't read the total clearly?

A. Instruct it to estimate the total from the visible items and continue
B. Use temperature 2 for creativity
C. Always reject receipts that are photos
D. Allow null, and send unclear receipts to a person for review

Answer: D

Explanation: Null plus human review prevents invented amounts.

### SDK - MCQ - 5.16
Topic: Understanding Run Results and Execution Items

Which RunResult attribute tells you which agent produced the final answer after a handoff?

A. starting_agent
B. last_agent
C. final_output
D. raw_responses

Answer: B

Explanation: last_agent is the agent that produced the final output.

### SDK - MCQ - 5.17
Topic: Designing and Validating Output Schemas

Which item type records the arguments a model sent to a tool?

A. ToolCallItem
B. MessageOutputItem
C. ToolCallOutputItem
D. HandoffOutputItem

Answer: A

Explanation: ToolCallItem holds the request, including tool name and arguments.

### SDK - MCQ - 5.18
Topic: Understanding Run Results and Execution Items

For an audit of refunds actually issued, what is the most trustworthy evidence?

A. The tool call and tool output items in new_items
B. The model's final sentence saying it issued a refund
C. The user's original request
D. The agent's instructions

Answer: A

Explanation: Items show what tools really did, not just what the model claims.

### SDK - MCQ - 5.19
Topic: Understanding Run Results and Execution Items

What does result.to_input_list() return?

A. Only the final answer, as a string
B. A list of the names of the tools that were called during the run
C. The raw HTTP responses
D. The original input plus all new items, ready for the next run

Answer: D

Explanation: It is used to continue a conversation with full history.

### SDK - MCQ - 5.20
Topic: Understanding Run Results and Execution Items

What does ItemHelpers.text_message_output(item) do?

A. Sends a message straight to the user's chat window
B. Converts a tool output to JSON
C. Counts tokens in a message
D. Extracts the plain text from a message item

Answer: D

Explanation: Message items contain content parts; the helper returns the text.

### SDK - MCQ - 5.21
Topic: Lifecycle Hooks

A run calls get_order, then issue_refund, then replies. How many turns is that?

A. One, because only one reply is seen
B. Two, one per tool
C. Three
D. Five in total

Answer: C

Explanation: Each model call is a turn: two to request tools and one to answer.

### SDK - MCQ - 5.22
Topic: Structured Agent Outputs

What is the default max_turns for a run?

A. 3
B. 10
C. 100
D. Unlimited

Answer: B

Explanation: Runs default to a limit of 10 turns.

### SDK - MCQ - 5.23
Topic: Agent Turns and Execution Limits

Which attribute of MaxTurnsExceeded helps you see what the agent did before stopping?

A. e.final_output, the partial answer
B. e.run_data, including new_items
C. e.max_tokens, the token limit reached
D. e.instructions

Answer: B

Explanation: run_data carries the items produced before the limit was hit.

### SDK - MCQ - 5.24
Topic: Agent Turns and Execution Limits

What does the 'max_turns' entry in error_handlers let you do?

A. Return a polite final output instead of raising the exception
B. Raise the turn limit automatically each time it is reached, so the run continues
C. Skip all tool calls
D. Restart the run from the beginning

Answer: A

Explanation: The handler supplies a final output when the limit is reached.

### SDK - MCQ - 5.25
Topic: Agent Turns and Execution Limits

Why is setting max_turns far too high a mistake?

A. Good runs become slower, because the SDK checks the limit on every turn
B. The SDK rejects values above 10
C. Bad runs waste more, increasingly costly, calls before they stop
D. It disables all tool calls for the agent

Answer: C

Explanation: Later turns resend more history, so runaway runs cost the most at the end.

### SDK - MCQ - 5.26
Topic: Configuring Agent Runs

What does RunConfig(model="gpt-5-mini") do?

A. Changes the default model for future agents created
B. Changes only the starting agent
C. Changes the model used by tools
D. Overrides the model of every agent in that run

Answer: D

Explanation: A run-level model applies to all agents in the run, including handoffs.

### SDK - MCQ - 5.27
Topic: Configuring Agent Runs

An agent sets temperature=0.2 and max_tokens=50. The RunConfig sets only max_tokens=800. What is used?

A. temperature default, max_tokens 800
B. temperature 0.2, max_tokens 50
C. An error, because settings conflict
D. temperature 0.2, max_tokens 800

Answer: D

Explanation: Run-level settings override only the values they provide.

### SDK - MCQ - 5.28
Topic: Configuring Agent Runs

A hospital app wants traces without patients' details. Which setting fits?

A. trace_include_sensitive_data=False
B. tracing_disabled=False, so every run is recorded
C. workflow_name="private", which hides the data
D. group_id=None

Answer: A

Explanation: This keeps the trace structure but leaves out inputs and outputs.

### SDK - MCQ - 5.29
Topic: Configuring Agent Runs

What is group_id typically used for?

A. Choosing which model each agent in the run should use
B. Limiting how many turns each run in the conversation may take
C. Linking the traces of all runs in one conversation
D. Grouping several tools into one toolset for an agent

Answer: C

Explanation: group_id lets you view related runs together.

### SDK - MCQ - 5.30
Topic: Configuring Agent Runs

Which setting belongs on the Agent rather than in a RunConfig?

A. The agent's output_type
B. A cheap model for every agent during tests
C. A group_id for a conversation
D. trace_include_sensitive_data for one app

Answer: A

Explanation: The output type is part of what the agent is.

### SDK - MCQ - 5.31
Topic: Understanding Run Results and Execution Items

Which call starts a streamed run?

A. await Runner.run_streamed(...), then read result.final_output once it completes
B. Runner.run_sync(..., stream=True), which prints text as it arrives
C. Agent.stream(...)
D. Runner.run_streamed(...) followed by async for over stream_events()

Answer: D

Explanation: run_streamed returns immediately; you iterate stream_events() to receive events.

### SDK - MCQ - 5.32
Topic: Streaming Agent Responses

Which event carries small pieces of text for a typing effect?

A. raw_response_event with ResponseTextDeltaEvent
B. agent_updated_stream_event, which fires on every new word
C. run_item_stream_event named tool_output, once per sentence
D. message_output_created only

Answer: A

Explanation: Text deltas arrive as raw response events.

### SDK - MCQ - 5.33
Topic: Agent Turns and Execution Limits

How does streaming change the total time a run takes?

A. It doesn't; the user just sees progress sooner
B. It roughly halves the time, because text is sent in parts
C. It doubles the time, because events are extra work
D. It removes tool calls

Answer: A

Explanation: Streaming changes when information arrives, not how long the run takes.

### SDK - MCQ - 5.34
Topic: Streaming Agent Responses

A user closes the chat while an agent is streaming. What should the app do?

A. Let it finish anyway, so that the result can be saved
B. Restart the run
C. Call result.cancel() to stop the run
D. Nothing; streamed runs stop automatically when the page closes

Answer: C

Explanation: Cancelling avoids spending tokens on an answer nobody will see.

### SDK - MCQ - 5.35
Topic: Streaming Agent Responses

Why is streaming usually unnecessary for an agent whose structured output goes straight into a database?

A. Structured outputs can't be streamed at all in the SDK, so it would fail
B. Databases reject streamed data
C. No person is watching, and partial JSON is not useful to show
D. Streaming makes validation fail

Answer: C

Explanation: Streaming helps people waiting; code consumes the final object.

### SDK - MCQ - 5.36
Topic: Lifecycle Hooks

What is the difference between RunHooks and AgentHooks?

A. RunHooks are synchronous functions, while AgentHooks must always be async
B. RunHooks see every agent in one run; AgentHooks see one agent in every run
C. RunHooks can only write logs, while AgentHooks can only send alerts to staff
D. There is no difference

Answer: B

Explanation: RunHooks attach to a run; AgentHooks attach to an agent.

### SDK - MCQ - 5.37
Topic: Lifecycle Hooks

Which hook would you use to time a courier API tool?

A. on_agent_start and on_agent_end
B. on_tool_start and on_tool_end
C. on_handoff
D. on_llm_start only

Answer: B

Explanation: The time between a tool's start and end measures its duration.

### SDK - MCQ - 5.38
Topic: Lifecycle Hooks

Which requirement should NOT be implemented with a hook?

A. Logging every tool call
B. Counting model calls for reports
C. Showing progress in a dashboard
D. Blocking refunds above Rs 2,000

Answer: D

Explanation: Prevention belongs in the tool or a guardrail; hooks are for observing.

### SDK - MCQ - 5.39
Topic: Lifecycle Hooks

Why keep hooks fast?

A. The SDK skips any hook that takes longer than a few milliseconds
B. Hooks have a one-second limit
C. Fast hooks are cheaper per token
D. They run inside the agent loop and slow every step

Answer: D

Explanation: Hooks are awaited during the run, so slow work delays it.

### SDK - MCQ - 5.40
Topic: Usage Tracking, Budgets and Prompt Caching

Where can you read the total token usage of a finished run?

A. result.context_wrapper.usage
B. result.final_output.usage, attached to the answer
C. agent.usage on the Agent object
D. Runner.usage

Answer: A

Explanation: The run context accumulates usage across all model calls.

### SDK - MCQ - 5.41
Topic: Usage Tracking, Budgets and Prompt Caching

What does usage.input_tokens_details.cached_tokens report?

A. Tokens the model has memorised for answering future questions faster
B. Input tokens served from the provider's prompt cache at a discount
C. Tokens deleted from history
D. Reasoning tokens

Answer: B

Explanation: Cached tokens are the part of the input that hit the prompt cache.

### SDK - MCQ - 5.42
Topic: Usage Tracking, Budgets and Prompt Caching

Which instruction layout gets the most benefit from prompt caching?

A. The current time first, then the fixed instructions, then the tools
B. Randomly shuffled sections on each call
C. Everything in one changing paragraph
D. Fixed instructions and tools first, changing details at the end

Answer: D

Explanation: Caching needs an identical prefix, so stable content goes first.

### SDK - MCQ - 5.43
Topic: Usage Tracking, Budgets and Prompt Caching

Why does a ten-call run cost far more than ten times a single short call?

A. Providers charge a fixed penalty for every extra call made in a run
B. Tools are billed per token
C. Each call resends the growing history, so later calls are larger
D. Output tokens double each call

Answer: C

Explanation: Input grows with every turn because history accumulates.

### SDK - MCQ - 5.44
Topic: Usage Tracking, Budgets and Prompt Caching

How can an application stop a run that exceeds a token budget while it is running?

A. Check context.usage in on_llm_end and raise an exception
B. Set max_turns to 0 so that the run never starts any model calls at all
C. Use output_type
D. Disable tracing

Answer: A

Explanation: A hook can check usage after each call and stop the run as an emergency brake.

### SDK - MCQ - 5.45
Topic: Usage Tracking, Budgets and Prompt Caching

Which is the simplest way to put a 30-second limit on a whole run?

A. max_turns=30, one turn per second
B. asyncio.wait_for(Runner.run(...), timeout=30)
C. ModelSettings(max_tokens=30) set on the agent itself
D. tool_choice="none"

Answer: B

Explanation: wait_for cancels the run if it takes longer than the timeout.

### SDK - MCQ - 5.46
Topic: Multimodal Inputs - Images and Files

Which models can read images sent as input_image parts?

A. Vision-capable models; check the provider's model list
B. Every model from every provider, with no exceptions at all
C. Only local models running on your own laptop through Ollama
D. No models; images must first be converted into text by hand

Answer: A

Explanation: Image and file support varies by model and must be checked.

### SDK - MCQ - 5.47
Topic: Agent Turns and Execution Limits

After a streamed run's event loop finishes, where is the final answer?

A. It is lost unless you saved every text delta yourself
B. Only inside the last raw_response_event that arrived
C. In result.final_output, as with a normal run
D. In the agent's instructions, which are updated automatically

Answer: C

Explanation: The streaming result holds final_output and new_items once streaming completes.

### SDK - MCQ - 5.48
Topic: Understanding Run Results and Execution Items

Which item type marks that a handoff to another agent actually took place?

A. ToolCallOutputItem, which records the result of a tool
B. ReasoningItem, which summarises the model's thinking
C. HandoffOutputItem
D. MessageOutputItem, which holds the model's text reply

Answer: C

Explanation: HandoffOutputItem records the completed handoff with source and target agents.

### SDK - MCQ - 5.49
Topic: Lifecycle Hooks

An AgentHooks object is attached to a refunds agent. When do its callbacks fire?

A. Only in runs where the refunds agent is the starting agent
B. In every run where that agent is involved
C. Only once, when the agent object is first created in code
D. Never, unless the same hooks are also passed to Runner.run

Answer: B

Explanation: Agent hooks follow the agent into every run that uses it.

### SDK - MCQ - 5.50
Topic: Usage Tracking, Budgets and Prompt Caching

Reasoning tokens appear in usage.output_tokens_details.reasoning_tokens. How are they billed?

A. They are free, because the user never sees the reasoning
B. As cached input tokens at a large discount
C. As output tokens
D. They are billed only when reasoning effort is set to high

Answer: C

Explanation: Reasoning is generated by the model and billed as output.
