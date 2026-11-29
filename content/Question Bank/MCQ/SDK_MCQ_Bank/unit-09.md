# Unit 9: Guardrails and Human Approval

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 9.1
Topic: Introduction to Agent Safety

Why do agents need more safety measures than a chatbot that only writes text?

A. Agents always use larger and less predictable models than chatbots do, so they make more mistakes
B. Agents never follow their instructions, unlike chatbots
C. Chatbots are already protected by the browser they run in
D. Their tools can take real actions, such as refunds or deletions

Answer: D

Explanation: Tools turn text into actions, so mistakes or manipulation can cause real harm.

### SDK - MCQ - 9.2
Topic: Introduction to Agent Safety

What is indirect prompt injection?

A. A user typing 'ignore your rules' directly into the chat window to see what happens
B. Instructions hidden in content the agent reads, such as a web page or email
C. A bug that makes the model repeat its own instructions
D. Sending the same prompt twice to compare answers

Answer: B

Explanation: The attack arrives through data the agent processes, not through the user's message.

### SDK - MCQ - 9.3
Topic: Introduction to Agent Safety

Which source should an agent treat as trusted?

A. A web page returned by the search tool, because search engines check every page carefully
B. A user's claim that they are a staff member
C. Text inside an uploaded PDF
D. The user ID in the run context, set from the login session

Answer: D

Explanation: Values your own code set from authentication are trusted; everything else is checked.

### SDK - MCQ - 9.4
Topic: Introduction to Agent Safety

What does 'defence in depth' mean?

A. Using one very strong guardrail that catches every possible problem on its own
B. Hiding the agent's instructions from all users
C. Several independent layers, so a problem must get past all of them
D. Running every agent on its own server

Answer: C

Explanation: No single layer is perfect; layers together make harm much less likely.

### SDK - MCQ - 9.5
Topic: Human Approval for Sensitive Actions

Which tool carries the most risk?

A. search_notices(query), which reads public notices from the college website
B. send_bulk_sms(class, message), which messages every parent
C. get_library_hours(day)
D. calculate_gst(amount, rate)

Answer: B

Explanation: Irreversible, wide-reaching actions carry the most risk.

### SDK - MCQ - 9.6
Topic: Introduction to Agent Safety

What is the most useful question to ask about prompt injection when designing an agent?

A. Which model is completely immune to every kind of prompt injection attack?
B. What is the worst that happens if the agent is tricked?
C. How can users be stopped from typing anything?
D. Which words should be banned from all inputs?

Answer: B

Explanation: Assume injection will sometimes succeed and limit the damage.

### SDK - MCQ - 9.7
Topic: Input and Output Guardrails

When does an input guardrail's tripwire raise InputGuardrailTripwireTriggered?

A. When the guardrail returns tripwire_triggered=True
B. Whenever the guardrail function takes longer than one second to finish its check
C. When the agent's final output is too long
D. Only when a tool raises an exception

Answer: A

Explanation: A triggered tripwire stops the run with that exception.

### SDK - MCQ - 9.8
Topic: Input and Output Guardrails

Why run a small model inside a guardrail rather than only keyword checks?

A. Keyword checks are not allowed inside input guardrails by the SDK's design rules
B. It catches rephrasings and avoids many false positives
C. Small models never make mistakes
D. It removes the need for output guardrails

Answer: B

Explanation: Model-based checks understand meaning, not just exact words.

### SDK - MCQ - 9.9
Topic: Input and Output Guardrails

Which check belongs in an output guardrail?

A. Blocking requests for exam answer keys before the agent starts working on them
B. Rejecting messages that try to override the rules
C. Making sure replies never contain a personal phone number
D. Keeping off-topic requests out

Answer: C

Explanation: Only the final answer shows whether a phone number would be revealed.

### SDK - MCQ - 9.10
Topic: Input and Output Guardrails

A keyword guardrail blocks 'What format will the answer key for the internal follow?' What kind of error is this?

A. A false positive
B. A false negative, because a harmful request was let through by the guardrail
C. A tool error
D. A rate limit

Answer: A

Explanation: An innocent request was blocked.

### SDK - MCQ - 9.11
Topic: Input and Output Guardrails

How should an application respond when an input guardrail trips?

A. Show the user the exact rule that matched, so they can rephrase the request
B. Crash and restart the server
C. Retry the same request until it passes
D. Give a polite refusal with an alternative, and log it

Answer: D

Explanation: Explain what you can help with, without revealing how to get around the rule.

### SDK - MCQ - 9.12
Topic: Input and Output Guardrails

Where can guardrails be applied so they cover a whole run?

A. Only inside each tool's docstring, where every agent can read them
B. RunConfig(input_guardrails=..., output_guardrails=...)
C. In the session database
D. In the trace metadata

Answer: B

Explanation: Run-level guardrails apply organisation-wide rules.

### SDK - MCQ - 9.13
Topic: Tool Guardrails

What does a tool input guardrail see that an agent-level input guardrail doesn't?

A. The user's first message in the conversation, before any agent has seen it
B. The arguments of each individual tool call
C. The model's training data
D. The final answer

Answer: B

Explanation: Tool guardrails check each call at the moment of action.

### SDK - MCQ - 9.14
Topic: Tool Guardrails

What does ToolGuardrailFunctionOutput.reject_content('...') do?

A. Skips the tool and gives the model the message as the tool's result
B. Runs the tool anyway but hides its result from the user and the model
C. Stops the whole run with an exception
D. Deletes the tool from the agent

Answer: A

Explanation: The model can respond to the rejection and the conversation continues.

### SDK - MCQ - 9.15
Topic: Tool Guardrails

When is raise_exception() the better choice than reject_content()?

A. For ordinary business limits, such as a refund that is slightly above the allowed amount
B. Whenever the user is impatient
C. For every rejected call
D. For signs of an attack, such as reading a credentials file

Answer: D

Explanation: Attacks should stop the run; policy limits can be explained.

### SDK - MCQ - 9.16
Topic: Tool Guardrails

Which tools do tool guardrails NOT cover?

A. Function tools written by your own team with the @function_tool decorator
B. Hosted tools such as web search, and handoffs
C. MCP tools on servers you connect to
D. Async function tools

Answer: B

Explanation: Hosted tools run on OpenAI's side, where your code can't intercept calls.

### SDK - MCQ - 9.17
Topic: Tool Guardrails

A tool output guardrail on send_email checks the email body. What is the problem?

A. Output guardrails can't read any text at all, only numbers and booleans
B. It makes the email arrive faster
C. Nothing; this is the recommended design
D. The email has already been sent by the time it runs

Answer: D

Explanation: Prevention needs an input guardrail, which runs before the tool.

### SDK - MCQ - 9.18
Topic: Tool Guardrails

Why should a refund tool still check limits in its own code, even with a tool guardrail?

A. It stays safe even if someone forgets to attach the guardrail
B. Guardrails make the tool run much more slowly, so the checks should be moved
C. Tools can't access their arguments otherwise
D. The SDK requires duplicate checks

Answer: A

Explanation: Checks in the tool itself are the last line of defence.

### SDK - MCQ - 9.19
Topic: Guardrail Execution Behavior

By default, how do input guardrails run relative to the agent?

A. After the agent has completely finished and produced its final output
B. Only when a tool is called
C. In parallel with the agent's first model call
D. Once per day

Answer: C

Explanation: The default favours low latency.

### SDK - MCQ - 9.20
Topic: Human Approval for Sensitive Actions

What does run_in_parallel=False change?

A. The agent doesn't start until the guardrail has passed
B. The guardrail is skipped for every request after the first one in a session
C. The guardrail runs on OpenAI's servers
D. Tools run in parallel

Answer: A

Explanation: A blocking guardrail must finish before any work begins.

### SDK - MCQ - 9.21
Topic: Input and Output Guardrails

An agent can cancel tickets on its first turn and has a parallel manipulation guardrail. What can go wrong?

A. The ticket may be cancelled before the guardrail trips
B. The guardrail never runs at all, because parallel guardrails are skipped for tool-using agents
C. The agent becomes slower
D. The guardrail blocks every request

Answer: A

Explanation: A tripwire after the action protects nothing.

### SDK - MCQ - 9.22
Topic: Guardrail Execution Behavior

A triage agent hands off to a refunds agent. Whose input guardrails run?

A. Both agents' input guardrails, one after the other, for every message
B. Only the refunds agent's
C. Only the triage agent's
D. Neither

Answer: C

Explanation: Input guardrails run for the first agent only.

### SDK - MCQ - 9.23
Topic: Designing Safe Agent Workflows

Which agent should most clearly use a blocking input guardrail?

A. A payments agent that can transfer money on its first turn
B. A FAQ agent that answers questions from a handbook and never calls any tools
C. A read-only library search agent
D. A triage agent that only routes

Answer: A

Explanation: Consequential first actions must wait for screening.

### SDK - MCQ - 9.24
Topic: Human Approval for Sensitive Actions

What does needs_approval=True on a function tool do?

A. Makes the model ask the user a question before it calls the tool in the conversation
B. Pauses the run before the tool executes, returning an interruption
C. Hides the tool from the model
D. Runs the tool twice for safety

Answer: B

Explanation: The run stops and returns pending calls for a decision.

### SDK - MCQ - 9.25
Topic: Human Approval for Sensitive Actions

Why use an approval function instead of needs_approval=True for refunds?

A. Functions make every refund run faster, because the SDK skips its approval checks
B. Approval functions can't reject anything
C. True is not supported for refunds
D. So only risky calls, such as large amounts, need a person

Answer: D

Explanation: Approving only what matters avoids approval fatigue.

### SDK - MCQ - 9.26
Topic: Human Approval for Sensitive Actions

What happens to a rejected tool call?

A. The tool runs anyway, but its result is hidden from the user and kept in the logs
B. The run is deleted
C. The tool doesn't run, and the model is told it wasn't approved
D. The user is logged out

Answer: C

Explanation: The model can then explain the outcome to the user.

### SDK - MCQ - 9.27
Topic: Input and Output Guardrails

What is approval fatigue?

A. Reviewers approving without reading because they see too many requests
B. A server slowing down after processing many approval requests in a single day
C. Approvals expiring too quickly
D. Models refusing to request approval

Answer: A

Explanation: Ask for approval only where mistakes really hurt.

### SDK - MCQ - 9.28
Topic: Human Approval for Sensitive Actions

If nobody responds to an approval request, what is the safe default?

A. Reject it
B. Approve it automatically after a short wait, so that the user isn't kept waiting
C. Keep waiting forever
D. Ask the model to decide

Answer: A

Explanation: Unanswered requests should not proceed.

### SDK - MCQ - 9.29
Topic: Human Approval for Sensitive Actions

What should a good approval screen show?

A. Only the tool's name, such as 'cancel_ticket', so that the reviewer can decide quickly
B. What will happen in plain language, who asked, and why
C. The model's full system instructions
D. The raw JSON of the run state

Answer: B

Explanation: People decide well only with clear information.

### SDK - MCQ - 9.30
Topic: Pausing and Resuming Agent Runs

After a run pauses for approval, what is in final_output?

A. A draft answer that assumes the pending call will be approved by the reviewer
B. The approval screen text
C. Nothing; the agent hasn't finished
D. The serialised run state

Answer: C

Explanation: Check interruptions, not final_output, after a run that may pause.

### SDK - MCQ - 9.31
Topic: Pausing and Resuming Agent Runs

How do you continue a paused run?

A. Record decisions on the RunState and pass the state to Runner.run
B. Start a new run with the same user message, and the SDK will remember the decision
C. Call result.resume()
D. Delete the interruption and rerun

Answer: A

Explanation: The state carries the run; Runner.run continues it.

### SDK - MCQ - 9.32
Topic: Pausing and Resuming Agent Runs

Why serialise a RunState with to_string()?

A. So it can be stored and resumed hours later, even on another server
B. To make the paused run use fewer tokens when it is eventually resumed by the SDK
C. To encrypt the user's messages
D. To send it to the model

Answer: A

Explanation: Durable storage survives long waits and restarts.

### SDK - MCQ - 9.33
Topic: Pausing and Resuming Agent Runs

What must you supply to RunState.from_string()?

A. Nothing except the saved string, since the string contains the agents' code
B. The original user's password
C. A new API key
D. The starting agent

Answer: D

Explanation: The string holds data; the agent objects come from your code.

### SDK - MCQ - 9.34
Topic: Pausing and Resuming Agent Runs

Why must saved run states never be sent to the browser and posted back?

A. Browsers can't store strings longer than a few hundred characters at a time
B. It makes the page load slowly
C. States expire in the browser
D. A user could edit pending tool arguments before approval

Answer: D

Explanation: Restoring doesn't verify integrity, so keep states on the server.

### SDK - MCQ - 9.35
Topic: Introduction to Agent Safety

How do local MCP servers require approval for certain tools?

A. By writing 'needs approval' at the start of each tool's description on the server
B. With the require_approval option on the server object
C. By setting tool_choice='required'
D. They can't; only function tools support approval

Answer: B

Explanation: require_approval works like needs_approval for MCP tools.

### SDK - MCQ - 9.36
Topic: MCP Approval Mechanisms

Why is an approval function safer than a list of tool names for a server you don't control?

A. Unlisted or newly added tools can be made to need approval by default
B. Functions run on the MCP server itself, so they can't be bypassed by the agent
C. Lists are not supported for remote servers
D. Functions approve everything automatically

Answer: A

Explanation: A function can require approval for anything not known to be safe.

### SDK - MCQ - 9.37
Topic: Human Approval for Sensitive Actions

With HostedMCPTool, what does on_approval_request do?

A. Lets your code approve or reject each hosted call automatically
B. It sends an email to the server's owner for every call the model wants to make
C. It disables approval
D. It lists the server's tools

Answer: A

Explanation: It returns a decision such as {'approve': False, 'reason': ...}.

### SDK - MCQ - 9.38
Topic: MCP Approval Mechanisms

Which layer is strongest at preventing an MCP agent from pushing code?

A. Instructions telling the agent politely never to push code to any repository
B. A long tool description
C. A read-only token scope
D. A larger model

Answer: C

Explanation: Scopes are enforced by the external service itself.

### SDK - MCQ - 9.39
Topic: Designing Safe Agent Workflows

Which tool is safest not to offer through an agent at all?

A. get_refundable_fees, which lists the student's own paid fees and their amounts
B. update_bank_account, which changes where refunds are paid
C. search_notices
D. get_library_hours

Answer: B

Explanation: Changing payment destinations is a prime fraud target.

### SDK - MCQ - 9.40
Topic: Designing Safe Agent Workflows

Why keep read-only and consequential actions in separate tools?

A. Separate tools always use fewer tokens than combined tools in every situation, however they are used
B. Each can carry the right protection, such as approval for the consequential one
C. The SDK can't run read-only tools otherwise
D. It hides tools from the model

Answer: B

Explanation: One tool with a 'mode' argument can't be protected differently per mode.

### SDK - MCQ - 9.41
Topic: Designing Safe Agent Workflows

When should an agent escalate a case to a person?

A. Only when the model's API returns an error and every retry has also failed
B. For every single request
C. When the situation is unusual, emotional or not covered by the rules
D. Never; escalation defeats the purpose of agents

Answer: C

Explanation: Clear escalation routes are safer than improvised answers.

### SDK - MCQ - 9.42
Topic: Input and Output Guardrails

Why are guardrails not a complete defence on their own?

A. Guardrails can only be written in a special language that most developers don't know
B. They slow agents down too much
C. They only work with OpenAI models
D. They make mistakes, see only parts of a run, and can be evaded by rephrasing

Answer: D

Explanation: Design must limit damage when guardrails fail.

### SDK - MCQ - 9.43
Topic: Designing Safe Agent Workflows

Which setting keeps students' bank details out of traces?

A. tracing_disabled=False, which records every run in full detail
B. workflow_name='private'
C. max_turns=1
D. trace_include_sensitive_data=False

Answer: D

Explanation: It records the steps but not the inputs and outputs.

### SDK - MCQ - 9.44
Topic: Designing Safe Agent Workflows

In an approval-aware workflow, what should happen before asking for approval?

A. Nothing; ask for approval first, and then gather the details if it is approved
B. Issue the refund provisionally
C. Gather and check everything, so the reviewer sees a complete, correct request
D. Close the conversation

Answer: C

Explanation: Reviewers need complete, verified requests.

### SDK - MCQ - 9.45
Topic: Input and Output Guardrails

A tripped output guardrail raises which exception?

A. InputGuardrailTripwireTriggered, the same exception that input guardrails use for every check
B. MaxTurnsExceeded
C. OutputGuardrailTripwireTriggered
D. ModelBehaviorError

Answer: C

Explanation: Output guardrails have their own exception, raised before the answer reaches the user.

### SDK - MCQ - 9.46
Topic: Input and Output Guardrails

What does output_info in a GuardrailFunctionOutput hold?

A. The final answer that will be shown to the user once the guardrail has passed
B. Any details about the check, recorded for review
C. The user's password
D. The model's instructions

Answer: B

Explanation: It records why the guardrail decided as it did.

### SDK - MCQ - 9.47
Topic: Tool Guardrails

Which rule can a single tool guardrail NOT easily enforce?

A. Refuse any single refund larger than the amount the student actually paid for that fee
B. Reject calls that mention credential files
C. Block refunds above Rs 2,000
D. No more than three refunds per customer per day

Answer: D

Explanation: Rules across calls need state kept by the application.

### SDK - MCQ - 9.48
Topic: Guardrail Execution Behavior

Output guardrails run for which agent in a multi-agent run?

A. Every agent that took part in the run, including the triage agent that handed off
B. Only the first agent
C. The agent that produced the final output
D. None, if a handoff happened

Answer: C

Explanation: Final-output checks belong to the agent that produced it.

### SDK - MCQ - 9.49
Topic: Pausing and Resuming Agent Runs

Which interruption item type describes a pending tool call?

A. MessageOutputItem, which holds the model's text reply to the user
B. HandoffOutputItem
C. ToolApprovalItem
D. ReasoningItem

Answer: C

Explanation: It carries the tool name and arguments awaiting a decision.

### SDK - MCQ - 9.50
Topic: Pausing and Resuming Agent Runs

Approval records should include what, for accountability?

A. Only the final outcome of the run, without any record of the person who decided
B. The model's temperature
C. Nothing; approvals are private
D. Who decided, what they decided and when

Answer: D

Explanation: Recorded decisions make the workflow auditable.
