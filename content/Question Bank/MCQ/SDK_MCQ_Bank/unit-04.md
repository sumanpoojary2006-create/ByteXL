# Unit 4: Building Agents with Tools

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 4.1
Topic: Tool Calling in Agentic Systems

In the tool-calling lifecycle, who actually runs the tool's code?

A. The model, on OpenAI's servers, during generation
B. The user's browser, when the reply is shown
C. Your application, after the model requests it
D. Nobody; the model predicts what the tool would return

Answer: C

Explanation: The model only writes a request; your application decides whether to run it and runs it.

### SDK - MCQ - 4.2
Topic: Tool Calling in Agentic Systems

What does the model receive to decide whether and how to use a tool?

A. The tool's name, description and argument schema
B. The tool's full Python source code, tests and comments
C. A list of every past call to the tool
D. Only the tool's name, with nothing else at all

Answer: A

Explanation: The model sees only the tool definition: name, description and JSON schema for arguments.

### SDK - MCQ - 4.3
Topic: Creating Function Tools

A strict schema guarantees a PNR argument is a string. What can it NOT guarantee?

A. That the value is a real, valid 10-digit PNR
B. That the argument is present in every call the model makes
C. That the argument is valid JSON
D. That the argument has the expected name

Answer: A

Explanation: Schemas guarantee shape, not meaning; tool code must still check values.

### SDK - MCQ - 4.4
Topic: Designing Effective Tool Interfaces

Which request most clearly needs a tool?

A. Explain what a waitlisted railway ticket actually means
B. What is my current attendance in DBMS?
C. Rewrite this email more politely
D. What is a Python dictionary used for?

Answer: B

Explanation: Private, live data such as attendance can only come from the college's systems.

### SDK - MCQ - 4.5
Topic: Tool Outputs, Failures and Side Effects

A tool returns None when a lookup finds nothing. What is the main risk?

A. The SDK crashes the whole run immediately with an error
B. The model has nothing clear to report and may guess
C. The tool runs twice by default
D. The user's API key is revealed

Answer: B

Explanation: Without a clear 'not found' message, the model may invent an answer.

### SDK - MCQ - 4.6
Topic: Working with Multiple Tools

Which kind of tool runs on OpenAI's servers rather than in your application?

A. A function tool decorated with @function_tool
B. A tool from a local MCP server process
C. Any tool written with async def
D. A hosted tool such as WebSearchTool

Answer: D

Explanation: Hosted tools like web search and code interpreter run on OpenAI's infrastructure.

### SDK - MCQ - 4.7
Topic: Understanding SDK Tool Categories

A bank says customer account data must never leave its own servers. Which approach fits a balance lookup?

A. A hosted tool, because it needs no code from the bank's side
B. A function tool running inside the bank's own application
C. A remote MCP server run by a third party
D. Asking the model to remember balances

Answer: B

Explanation: Function tools run in your own process, keeping data on your infrastructure.

### SDK - MCQ - 4.8
Topic: Understanding SDK Tool Categories

What is the main benefit of connecting an agent to an existing MCP server?

A. It makes the underlying model itself noticeably smarter at reasoning
B. Reusing ready-made tools instead of writing the integration
C. It removes the need for any API keys
D. It works only with OpenAI models

Answer: B

Explanation: MCP packages tools once so many agents and frameworks can reuse them.

### SDK - MCQ - 4.9
Topic: Working with Multiple Tools

Why might a hosted tool stop working after switching an agent to a local Ollama model?

A. Local models can't read JSON
B. Ollama blocks all internet access for every tool by design
C. The SDK deletes hosted tools on switch
D. Hosted tools work only with OpenAI models

Answer: D

Explanation: Hosted tools run next to OpenAI models and aren't available to other providers.

### SDK - MCQ - 4.10
Topic: Tool Calling in Agentic Systems

Where does @function_tool get a tool's description from?

A. From the function's return type
B. From the variable names inside the body
C. From the function's docstring
D. From the agent's instructions

Answer: C

Explanation: The first part of the docstring becomes the tool description.

### SDK - MCQ - 4.11
Topic: Creating Function Tools

A tool parameter has no type hint. What is the effect?

A. The SDK refuses to start the run until a hint is added
B. The parameter is hidden from the model
C. It is treated as an integer
D. The model gets no guidance about what value to send

Answer: D

Explanation: Type hints become the schema; without one, the model has little to go on.

### SDK - MCQ - 4.12
Topic: Creating Function Tools

In the SDK's default strict mode, how does a parameter with a default value appear?

A. It is omitted from the schema
B. It is optional, and the model usually skips sending it
C. It is listed as required, with the default shown
D. It causes a validation error

Answer: C

Explanation: Strict mode lists all parameters as required; the default appears as guidance.

### SDK - MCQ - 4.13
Topic: Creating Function Tools

A tool returns a Python dict. What does the model receive?

A. Perfectly formatted JSON every time, converted by the SDK
B. Nothing, because dicts aren't allowed
C. Python's str() text of the dict, e.g. with single quotes
D. Only the dict's first key

Answer: C

Explanation: Non-string returns are converted with str(), so build JSON yourself with json.dumps if you want JSON.

### SDK - MCQ - 4.14
Topic: Creating Function Tools

Which type hint restricts a 'language' argument to English, Hindi or Telugu?

A. str with a comment listing the options
B. list[str] with three items
C. Any, with a docstring note
D. Literal["English", "Hindi", "Telugu"]

Answer: D

Explanation: Literal becomes an enum in the schema, limiting the allowed values.

### SDK - MCQ - 4.15
Topic: Tool Calling in Agentic Systems

Which tool name is best for a clinic agent?

A. cancel_appointment
B. handle_everything_for_clinic
C. tool2
D. process_request_generic

Answer: A

Explanation: A clear verb-noun name says exactly what action the tool performs.

### SDK - MCQ - 4.16
Topic: Designing Effective Tool Interfaces

An agent often 'checks availability' by trying to book. What usually fixes this best?

A. Switching the agent to a much larger and more expensive model with more reasoning effort
B. Removing the docstring from list_available_slots
C. Raising max_turns so it has more attempts
D. Saying when not to use book_appointment and pointing to list_available_slots

Answer: D

Explanation: A 'when not to use' sentence that names the right tool prevents this confusion.

### SDK - MCQ - 4.17
Topic: Designing Effective Tool Interfaces

Why is one manage_booking(action, ...) tool usually worse than separate book, reschedule and cancel tools?

A. Python can't route on an action argument
B. Each call must get the action and its arguments right, and access can't differ per action
C. The SDK limits each tool to two parameters
D. Separate tools are always cheaper per token, so one combined tool costs more on every single call

Answer: B

Explanation: Focused tools are easier to choose correctly and allow different permissions per action.

### SDK - MCQ - 4.18
Topic: Designing Effective Tool Interfaces

What should a date parameter's description include?

A. Nothing at all, because the model already knows every date format in use
B. The expected format with an example, e.g. YYYY-MM-DD, "2026-03-14"
C. The developer's name and email
D. A reminder to be careful

Answer: B

Explanation: Stating the format with an example stops the model choosing its own format.

### SDK - MCQ - 4.19
Topic: Designing Effective Tool Interfaces

Two tools, search and find_course, both fit 'What are the prerequisites for DBMS?'. What is the core problem?

A. The tools' descriptions overlap, so the choice is ambiguous
B. The model is too small to handle two tools at once in the same agent
C. Course data can't be searched
D. Tools can't share a topic

Answer: A

Explanation: Overlapping definitions lead to inconsistent tool choices.

### SDK - MCQ - 4.20
Topic: Tool Calling in Agentic Systems

What happens to all of an agent's tool definitions on every turn?

A. They are sent to the model with the conversation
B. They are sent once, at the very start of the run only
C. They are cached on the model permanently
D. Only the most recently used one is sent

Answer: A

Explanation: Every registered definition is sent on every call, costing tokens and attention.

### SDK - MCQ - 4.21
Topic: Working with Multiple Tools

A helpdesk agent with 34 tools often picks the wrong one. What usually helps most?

A. Adding even more tools so that every possible gap in coverage is filled
B. Shortening every tool name to one letter
C. Splitting the work into specialised agents with small toolsets
D. Turning off all tool descriptions

Answer: C

Explanation: Smaller, focused toolsets let the model choose more accurately.

### SDK - MCQ - 4.22
Topic: Working with Multiple Tools

Why is giving close_complaint only to the warden's agent a security measure?

A. The warden's agent uses a model that is more trustworthy than the student agent's
B. A tool not in an agent's list can't be called by that agent
C. It encrypts the complaint data
D. It makes the tool faster

Answer: B

Explanation: An agent's model can only use tools in its own list.

### SDK - MCQ - 4.23
Topic: Working with Multiple Tools

get_student_info and fetch_student_details return the same data from the same table. Best fix?

A. Split each of them further into smaller tools
B. Add a third similar tool
C. Give them longer names
D. Merge them or remove one

Answer: D

Explanation: Duplicate tools only create confusion.

### SDK - MCQ - 4.24
Topic: Tool Chaining and Dependent Calls

In a chained call, where does the order ID for issue_refund come from?

A. The SDK copies it automatically from the previous function's return value
B. The model reads it from the earlier tool result in its context
C. It is stored in the agent's instructions
D. It is generated randomly by the tool

Answer: B

Explanation: Results go back into the context, and the model reuses values from them.

### SDK - MCQ - 4.25
Topic: Designing Effective Tool Interfaces

Which request is best handled with parallel tool calls?

A. Find my last order and cancel it
B. Book the earliest free slot
C. Show my attendance in DS, DBMS and OS
D. Check my PNR, then email me if confirmed

Answer: C

Explanation: The three attendance lookups are independent of each other.

### SDK - MCQ - 4.26
Topic: Working with Multiple Tools

Three independent async lookups each take about 1 second. Requested in one turn, roughly how long do they take?

A. About 1 second
B. About 3 seconds
C. About 0.3 seconds
D. About 2 seconds

Answer: A

Explanation: The SDK runs parallel calls concurrently, so the time is close to the slowest one.

### SDK - MCQ - 4.27
Topic: Tool Chaining and Dependent Calls

When might you set parallel_tool_calls=False?

A. For any read-only lookup, so that results arrive in a predictable order
B. When using async tools
C. When two tools write to the same record and order matters
D. When the model is very large

Answer: C

Explanation: Turning parallel calls off avoids conflicting side effects.

### SDK - MCQ - 4.28
Topic: Tool Chaining and Dependent Calls

A refund chain should never refund more than the missing items' value. Where should that rule be enforced?

A. Only in the instructions, because the model always follows its instructions exactly
B. Only in the user's message
C. In the instructions and checked again inside the refund tool's code
D. Nowhere; the model handles it

Answer: C

Explanation: Instructions guide the model; code guarantees the rule even when the model errs.

### SDK - MCQ - 4.29
Topic: Integrating External APIs as Tools

Why prefer httpx.AsyncClient inside agent tools?

A. It returns smaller responses than the synchronous client does
B. It lets other work continue while waiting for the network
C. It removes the need for timeouts
D. It works without an internet connection

Answer: B

Explanation: Async requests don't block the event loop that runs the agent.

### SDK - MCQ - 4.30
Topic: Integrating External APIs as Tools

Where should an external API's key be placed?

A. In the agent's instructions
B. As a tool argument, so that the model supplies it with every request it makes
C. Read from an environment variable inside the tool and sent in a header
D. In the tool's description

Answer: C

Explanation: Keys stay in code-side configuration; the model never sees them.

### SDK - MCQ - 4.31
Topic: Integrating External APIs as Tools

An API returns 4,000 tokens of JSON but the agent needs status and ETA. The tool should:

A. Return a short summary with the needed fields
B. Return the full JSON so that nothing could possibly be lost
C. Return nothing and let the model guess
D. Return the raw bytes of the response

Answer: A

Explanation: Small, focused results save tokens on every later turn and reduce mistakes.

### SDK - MCQ - 4.32
Topic: Integrating External APIs as Tools

A tracking API returns 404 for the user's AWB number. A helpful tool response is:

A. 'Error'
B. No shipment found for that AWB; ask the user to check the number
C. The full HTTP headers of the response, for the model to interpret
D. An empty string

Answer: B

Explanation: The message explains the problem and what to do next.

### SDK - MCQ - 4.33
Topic: Integrating External APIs as Tools

What does response.raise_for_status() do in httpx?

A. Raises an exception for 4xx and 5xx responses
B. Retries the request automatically until the server responds
C. Converts the body to JSON
D. Sets a default timeout

Answer: A

Explanation: It turns error status codes into exceptions so failures aren't silently ignored.

### SDK - MCQ - 4.34
Topic: Understanding SDK Tool Categories

Why should a fee tool take the student's identity from the run context instead of a model argument?

A. Context values are processed much faster than arguments generated by the model
B. The model can't handle strings
C. Arguments are limited to numbers
D. A user could type someone else's roll number, and the model would pass it on

Answer: D

Explanation: Identity from the login session can't be changed by what the user types.

### SDK - MCQ - 4.35
Topic: Tool Calling in Agentic Systems

Is the run context sent to the model?

A. Yes, it is added to the model's input on every turn
B. Only its first field is sent
C. Only when a tool fails
D. No, it is available only to your code

Answer: D

Explanation: The run context is a Python object for tools and other code; the model never sees it.

### SDK - MCQ - 4.36
Topic: Agent Context and Dependency Injection

A tool's first parameter is ctx: RunContextWrapper[PortalContext]. How does it appear in the schema?

A. It doesn't appear; the SDK fills it in
B. As a required object argument that the model must fill in
C. As an optional string
D. As the tool's description

Answer: A

Explanation: The SDK injects the context wrapper and leaves it out of the model-facing schema.

### SDK - MCQ - 4.37
Topic: Agent Context and Dependency Injection

What is the main testing benefit of passing a database client through the context?

A. Tests can then run directly against the real production database
B. The model writes the tests
C. It removes the need for tests
D. A fake database can be passed in tests without changing tools

Answer: D

Explanation: Dependency injection lets you swap real services for fakes.

### SDK - MCQ - 4.38
Topic: Tool Calling in Agentic Systems

When does the SDK call an instructions function?

A. Once, when the Agent object is created
B. Before every model call in the run
C. Only when a tool fails
D. Only when the user asks for it

Answer: B

Explanation: Dynamic instructions are evaluated for each model call.

### SDK - MCQ - 4.39
Topic: Dynamic Agent Instructions

Why add today's date to dynamic instructions for a booking agent?

A. It makes replies shorter, because the model then has less to explain to the user
B. The SDK requires a date
C. It enables prompt caching
D. Models don't know the current date, so 'tomorrow' is otherwise meaningless

Answer: D

Explanation: The model has no clock; your code must supply the date.

### SDK - MCQ - 4.40
Topic: Designing Effective Tool Interfaces

What is good practice for the layout of dynamic instructions?

A. Generate entirely different instruction text for every user and every turn
B. Put the whole context object into the text
C. Change the wording on every turn
D. Keep a long stable part first and a short personalised part after it

Answer: D

Explanation: A stable prefix is easier to test and benefits from prompt caching.

### SDK - MCQ - 4.41
Topic: Tool Chaining and Dependent Calls

Which detail is best kept as fixed instruction text?

A. The customer's membership tier
B. "Never promise a refund before checking the order."
C. Today's date and the current time, which change daily
D. The customer's city

Answer: B

Explanation: Rules that apply to everyone belong in the stable part.

### SDK - MCQ - 4.42
Topic: Controlling Tool Selection and Execution

Why does reset_tool_choice default to True?

A. So a forced tool_choice doesn't force a tool on every turn and loop forever
B. To make the very first model call in each run noticeably faster than later ones
C. To hide tools from the model
D. To reset the conversation history

Answer: A

Explanation: After a tool call, tool_choice returns to auto so the model can give a final answer.

### SDK - MCQ - 4.43
Topic: Controlling Tool Selection and Execution

Only staff should be able to use waive_late_fee. Which is most reliable?

A. Use is_enabled with a function that checks the context
B. Write 'staff only' clearly in capital letters in the instructions
C. Give the tool a long description
D. Set temperature to 0

Answer: A

Explanation: A disabled tool isn't offered, so no prompt can get the model to call it.

### SDK - MCQ - 4.44
Topic: Controlling Tool Selection and Execution

What does tool_use_behavior="stop_on_first_tool" do?

A. Stops the agent from using any tools
B. Runs only the first tool in the list
C. Returns the first tool's output as the final output without another model call
D. Stops the run after the very first turn, whether or not any tool was actually called

Answer: C

Explanation: The tool output becomes the final answer and the model isn't called again.

### SDK - MCQ - 4.45
Topic: Designing Effective Tool Interfaces

Which tool_choice value prevents any tool calls?

A. "auto"
B. "required"
C. "none"
D. The tool's name

Answer: C

Explanation: tool_choice="none" stops the model calling tools.

### SDK - MCQ - 4.46
Topic: Tool Outputs, Failures and Side Effects

In SDK 0.24, what does the model see by default when a function tool raises an exception?

A. A generic message saying an error occurred and to try again
B. The full stack trace, including internal file names and line numbers
C. Nothing; the run silently ends
D. The exception's internal file paths

Answer: A

Explanation: The default hides internal details and sends a generic message.

### SDK - MCQ - 4.47
Topic: Integrating External APIs as Tools

What does failure_error_function=None do?

A. Hides every error from the model completely and lets the run continue
B. Lets the exception stop the run and reach your code
C. Retries the tool five times
D. Returns an empty string

Answer: B

Explanation: With None, errors are raised instead of being turned into messages.

### SDK - MCQ - 4.48
Topic: Tool Outputs, Failures and Side Effects

Which failure is NOT recoverable by the agent itself?

A. The user gave an order ID that doesn't exist in the order system
B. An appointment slot was just taken
C. The server's payment API key is missing from configuration
D. A date was entered as 31/02/2026

Answer: C

Explanation: Configuration errors need a developer; the agent can't fix them.

### SDK - MCQ - 4.49
Topic: Tool Calling in Agentic Systems

Which tool is state-changing?

A. get_pnr_status
B. search_books
C. cancel_ticket
D. calculate_gst

Answer: C

Explanation: Cancelling changes the booking and triggers a refund.

### SDK - MCQ - 4.50
Topic: Working with Multiple Tools

A search tool can return 500 results. Which approach is best?

A. Return the top few with a note on how to get more
B. Return all 500 so that the model has complete information
C. Return only the count of results
D. Return a random selection without saying so

Answer: A

Explanation: Limiting and paginating keeps context small while letting the agent ask for more.

### SDK - MCQ - 4.51
Topic: Tool Outputs, Failures and Side Effects

What does the principle of least privilege mean for agents?

A. Use the smallest model available for every agent, to save cost and reduce risk
B. Keep instructions as short as possible
C. Let users decide their own permissions
D. Give each agent and tool only the access it needs, enforced in code

Answer: D

Explanation: Limiting access means a mistaken or manipulated model can't cause serious harm.
