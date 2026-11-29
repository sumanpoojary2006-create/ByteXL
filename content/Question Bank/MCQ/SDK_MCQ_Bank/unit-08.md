# Unit 8: Multi-Agent Systems

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 8.1
Topic: Multi-Agent System Fundamentals

What is the main benefit of agent specialisation?

A. Focused instructions and small toolsets that the model follows accurately
B. Every agent can use every tool in the system, so nothing is ever missing from any conversation
C. It removes the need for any instructions, since each agent knows its role
D. It guarantees that the system makes fewer model calls than one agent would

Answer: A

Explanation: Specialists have short instructions and few tools, which improves accuracy.

### SDK - MCQ - 8.2
Topic: Multi-Agent System Fundamentals

What does context isolation mean in a multi-agent system?

A. Each agent runs on a different physical server in a separate data centre
B. Agents can never exchange any information with each other at all
C. Each agent works with only the information its own job needs
D. The user's messages are hidden from every agent in the system

Answer: C

Explanation: For example, a researcher reads long sources but returns only a short summary to the main agent.

### SDK - MCQ - 8.3
Topic: Multi-Agent System Fundamentals

When is a single agent usually the better choice?

A. When areas need very different tools, rules and permissions
B. When tasks share most tools and rules and the toolset stays small
C. When one part of the work needs a much stronger model than the rest
D. When long research would otherwise flood the main conversation's context

Answer: B

Explanation: Extra agents add cost and failure points without benefit for small, shared tasks.

### SDK - MCQ - 8.4
Topic: Multi-Agent System Fundamentals

What is a sensible rule for deciding to split into multiple agents?

A. Always start with as many agents as there are departments
B. Split whenever the instructions run longer than a paragraph
C. Split only when you can name the specific problem the split solves
D. Never split; one agent can always do everything with enough tools

Answer: C

Explanation: Wrong tool choices, conflicting rules or overflowing context are concrete reasons.

### SDK - MCQ - 8.5
Topic: Agent Handoffs

After a handoff, who produces the reply to the user?

A. The triage agent, which rewrites the specialist's notes
B. Both agents, one after the other, in the same turn
C. The specialist agent that took over at the handoff
D. Your own Python code, which writes the reply itself

Answer: C

Explanation: Control transfers to the specialist, which answers.

### SDK - MCQ - 8.6
Topic: Agent Handoffs

How does the triage model see a handoff to an agent named 'Hostel Agent'?

A. As a line in its instructions saying the hostel agent exists
B. As an MCP server listed among the agent's mcp_servers
C. It doesn't see it; the runner chooses the specialist itself
D. As a tool named transfer_to_hostel_agent that it can call

Answer: D

Explanation: Handoffs are presented to the model as special tools.

### SDK - MCQ - 8.7
Topic: Designing Reliable Multi-Agent Systems

Which field does the triage agent rely on to choose a specialist?

A. The specialist's handoff_description text
B. The specialist's model name and model settings
C. The specialist's output_type and its fields
D. The specialist's tools list and their names

Answer: A

Explanation: handoff_description works like a tool description for routing.

### SDK - MCQ - 8.8
Topic: Multi-Agent System Fundamentals

For the student's next message, which agent should usually start the run?

A. Always the triage agent, so routing is repeated every time
B. A brand-new agent created for the follow-up message
C. The agent in result.last_agent, which answered last
D. The agent that has the largest number of tools

Answer: C

Explanation: The specialist that owns the conversation should continue it.

### SDK - MCQ - 8.9
Topic: Customizing Agent Handoffs

What is on_handoff used for?

A. Changing the name of the specialist agent that receives the conversation
B. Filtering which tools the receiving specialist is allowed to use
C. Running code at the moment of transfer, such as logging or alerts
D. Choosing which model the receiving specialist runs on

Answer: C

Explanation: The callback runs side effects when the handoff happens.

### SDK - MCQ - 8.10
Topic: Customizing Agent Handoffs

What does input_type on a handoff do?

A. Requires structured data, validated and passed to on_handoff
B. Restricts the handoff to text-only conversations, never images
C. Converts the conversation history into JSON for the specialist
D. Sets the output type of the specialist agent that receives it

Answer: A

Explanation: Handoff parameters make the model provide fields like reason and order ID.

### SDK - MCQ - 8.11
Topic: Customizing Agent Handoffs

What does input_filter=handoff_filters.remove_all_tools change?

A. The specialist loses its own tools for the rest of the run
B. The specialist doesn't see earlier tool calls and their results
C. The triage agent can no longer call any tools before handing off
D. All tool definitions are deleted from every agent in the system

Answer: B

Explanation: Filters change the history passed to the next agent.

### SDK - MCQ - 8.12
Topic: Customizing Agent Handoffs

Why might you use tool_description_override on an escalation handoff?

A. To make the handoff run faster on the provider's servers
B. To hide the handoff from the trace dashboard
C. To pass structured data to the supervisor
D. To state exactly when the model should hand off

Answer: D

Explanation: Precise conditions reduce over- or under-escalation.

### SDK - MCQ - 8.13
Topic: Multi-Agent System Fundamentals

With Agent.as_tool(), what does the specialist see?

A. Only the input text the manager sends in the tool call
B. The whole conversation between the user and the manager agent so far
C. The manager's instructions together with its own
D. Every tool result the manager has received in this run

Answer: A

Explanation: The nested run starts from the tool input only.

### SDK - MCQ - 8.14
Topic: Multi-Agent System Fundamentals

After a manager calls a specialist as a tool, who is result.last_agent?

A. The specialist agent that was called most recently
B. Whichever agent used more tokens during the run
C. None; it is reset to empty once the tool returns
D. The manager, because it keeps control of the run

Answer: D

Explanation: The manager keeps control throughout.

### SDK - MCQ - 8.15
Topic: Designing Reliable Multi-Agent Systems

Why should a manager's request to a specialist tool be self-contained?

A. The specialist sees nothing except that request
B. Specialists reject requests longer than one sentence
C. Tool inputs are always shown to the user
D. Self-contained requests are cheaper per token

Answer: A

Explanation: Anything not in the input is unknown to the specialist.

### SDK - MCQ - 8.16
Topic: Agents as Tools

What does custom_output_extractor let you do?

A. Choose what the manager gets back from the specialist
B. Change the specialist's instructions while it runs
C. Extract the user's personal data from the conversation
D. Stop the manager after the first tool call it makes

Answer: A

Explanation: You can return a particular field or result instead of the final message.

### SDK - MCQ - 8.17
Topic: Handoffs vs Agents as Tools

What is the key difference between a handoff and an agent used as a tool?

A. Handoffs are cheaper, since the model needn't decide anything first
B. Agent tools can only be used with OpenAI models, unlike handoffs
C. Handoffs can't pass any history to the next agent at all
D. Handoffs transfer control; agent tools return a result and keep control

Answer: D

Explanation: Control transfers with handoffs and is retained with agents as tools.

### SDK - MCQ - 8.18
Topic: Handoffs vs Agents as Tools

A refund specialist needs to ask the customer for a photo of the damage. Which pattern fits?

A. Agent as tool, so the manager stays in control and relays
B. Handoff, so the specialist talks to the customer directly
C. Parallel runs of both agents with asyncio.gather
D. A code-driven pipeline with no conversation at all

Answer: B

Explanation: A specialist that needs dialogue with the user should receive a handoff.

### SDK - MCQ - 8.19
Topic: Handoffs vs Agents as Tools

A translator agent is set up as a handoff target. What goes wrong?

A. Nothing; translation works the same way in either pattern
B. The translation is shown to the user twice in a row
C. The user's next message goes to an agent that only translates
D. The manager can't call any of its other tools

Answer: C

Explanation: Bounded tasks like translation should be tools, not conversation owners.

### SDK - MCQ - 8.20
Topic: Agents as Tools

A report combines analysis from a statistics agent and a finance agent. Which pattern fits?

A. Handoffs from one to the other in turn, ending with finance
B. A single agent with no specialists to help it
C. Two separate conversations with the same user
D. Agents as tools under a manager that combines both results

Answer: D

Explanation: A manager combines several specialists' outputs into one answer.

### SDK - MCQ - 8.21
Topic: Sequential Multi-Agent Workflows

What makes a workflow 'deterministic chaining'?

A. A model decides the order of stages each time based on the request
B. Every stage uses exactly the same model and settings
C. Your code runs the agents in a fixed order, the same every time
D. The stages all run at the same time in parallel

Answer: C

Explanation: The path is fixed by your program, not a model.

### SDK - MCQ - 8.22
Topic: Designing Reliable Multi-Agent Systems

Why pass structured outputs between pipeline stages?

A. They make each stage run faster on the provider's servers
B. Free text is never allowed as input to any agent stage
C. They hide the data from all of the later stages
D. Validated fields don't drift, and code can check them

Answer: D

Explanation: Structured data travels exactly and can be checked in code.

### SDK - MCQ - 8.23
Topic: Sequential Multi-Agent Workflows

Stage 1 extracts an income of Rs 25,000 instead of Rs 2,50,000. What is the main risk?

A. Stage 2 will refuse to run on the wrong income figure
B. The pipeline will run out of tokens halfway through
C. Later stages build confident but wrong results on it
D. Nothing; stage 3 will fix it automatically later

Answer: C

Explanation: Errors flow down the chain; check values between stages.

### SDK - MCQ - 8.24
Topic: Sequential Multi-Agent Workflows

Which check belongs in code between stages, not in an agent?

A. Judging whether a written statement of need is convincing
B. Writing a polite and friendly decision letter
C. Checking that CGPA is between 0 and 10 before moving on
D. Reading a scanned application form and its handwriting

Answer: C

Explanation: Exact range checks are cheap and reliable in code.

### SDK - MCQ - 8.25
Topic: Parallel Multi-Agent Workflows

Three independent agent runs take 9, 7 and 3 seconds. Run in parallel, about how long does the batch take?

A. 19 seconds, the sum of all three runs
B. 3 seconds, the fastest of the three runs
C. 6.3 seconds, the average of the three runs
D. 9 seconds, the slowest of the three runs

Answer: D

Explanation: Parallel runs take about as long as the slowest one.

### SDK - MCQ - 8.26
Topic: Parallel Multi-Agent Workflows

Does running agents in parallel reduce token cost?

A. No, it reduces waiting time, not the amount of work
B. Yes, it roughly divides the cost by the number of agents
C. Yes, parallel runs share a single context window
D. No, running in parallel always doubles the total cost

Answer: A

Explanation: Each agent still makes the same calls; only the waiting overlaps.

### SDK - MCQ - 8.27
Topic: Parallel Multi-Agent Workflows

What is fan-out, fan-in?

A. Several agents work in parallel, then one step combines the results
B. Sending one agent's output to every user at once, as a broadcast
C. A loop that repeats until the critic approves the draft
D. A chain where each agent hands off to the next one

Answer: A

Explanation: Work spreads out to independent agents and comes back together.

### SDK - MCQ - 8.28
Topic: Parallel Multi-Agent Workflows

Why limit how many agents run at once in a large fan-out?

A. asyncio can only run three tasks at a time
B. Provider rate limits can trigger errors
C. Parallel runs give lower-quality answers
D. The SDK forbids more than five runs

Answer: B

Explanation: A semaphore keeps request rates within limits.

### SDK - MCQ - 8.29
Topic: Parallel Multi-Agent Workflows

What does asyncio.gather(..., return_exceptions=True) allow?

A. Exceptions are silently deleted and never reach your own code
B. Failures are returned alongside successes, so partial results work
C. Every failed run is retried automatically until one succeeds
D. Runs are executed in sequence, not at the same time as before

Answer: B

Explanation: The fan-in step can then decide how to handle each failure.

### SDK - MCQ - 8.30
Topic: Model-Driven vs Code-Driven Orchestration

Which decision should be code-driven?

A. Understanding a rambling, mixed-language message from a student
B. Noticing that a complaint unexpectedly involves two departments
C. Choosing which research tools suit an open-ended question
D. Sending every refund above Rs 2,000 to a supervisor

Answer: D

Explanation: Hard rules should be guaranteed by code.

### SDK - MCQ - 8.31
Topic: Model-Driven vs Code-Driven Orchestration

What is the main strength of model-driven orchestration?

A. Flexibility with unexpected requests and unusual phrasing
B. The same input always takes the same path through the system
C. No model calls are ever spent on coordination steps
D. Hard rules are guaranteed to hold in every case

Answer: A

Explanation: Models handle what nobody anticipated.

### SDK - MCQ - 8.32
Topic: Model-Driven vs Code-Driven Orchestration

In a classify-then-route hybrid, what does the model do?

A. It decides whether to alert the duty officer, every single time
B. It understands the request and returns a structured label
C. It executes the specialist agents in a fixed order
D. It enforces the approval limits for each request

Answer: B

Explanation: The model classifies; code routes and enforces rules.

### SDK - MCQ - 8.33
Topic: Model-Driven vs Code-Driven Orchestration

Why use a Literal for the classifier's department field?

A. Literals make the classifier model run faster on every request
B. The model can only return labels the code knows how to route
C. Literals are required for every kind of output type
D. It hides the label from the trace and the logs

Answer: B

Explanation: Free-text labels would break a dictionary lookup unpredictably.

### SDK - MCQ - 8.34
Topic: Multi-Agent Coordination and Iterative Patterns

Which pattern separates thinking about a task from carrying it out?

A. Planner-executor, which plans first and then runs
B. Router, which sends each request to one specialist
C. Generator-critic, which revises drafts in rounds
D. Fan-out, fan-in, which runs workers in parallel

Answer: A

Explanation: A planner writes the steps; an executor performs them.

### SDK - MCQ - 8.35
Topic: Multi-Agent Coordination and Iterative Patterns

Why must a generator-critic loop be bounded?

A. The two can disagree forever, and each round costs more runs
B. The SDK refuses any loop that lasts beyond one revision round
C. Critics can only review short pieces, so long drafts must be split
D. Bounded loops always produce a perfect final output

Answer: A

Explanation: A round limit, plus a plan for when it is reached, controls cost.

### SDK - MCQ - 8.36
Topic: Multi-Agent Coordination and Iterative Patterns

What makes a critic agent most useful?

A. Asking it simply whether the draft looks good enough to publish
B. Setting a much higher temperature for its replies
C. Concrete criteria such as facts to check or tests to run
D. Letting it rewrite the whole draft by itself instead

Answer: C

Explanation: Vague critics suggest endless small changes.

### SDK - MCQ - 8.37
Topic: Multi-Agent Coordination and Iterative Patterns

When the refinement limit is reached without approval, what is good practice?

A. Return the last draft as if it had been approved by the critic
B. Return the best attempt with a warning, or pass it to a person
C. Delete the draft and return nothing at all to the user
D. Restart the whole loop from scratch with a new draft

Answer: B

Explanation: Hiding unapproved output misleads everyone downstream.

### SDK - MCQ - 8.38
Topic: Worker Failures and Multi-Agent Recovery

Which worker failure is hardest to detect?

A. A valid, confident but wrong output
B. A MaxTurnsExceeded exception raised by the worker's run
C. A RateLimitError from the model provider
D. A ModelBehaviorError for invalid JSON

Answer: A

Explanation: Nothing signals a wrong-but-valid result; only checks catch it.

### SDK - MCQ - 8.39
Topic: Worker Failures and Multi-Agent Recovery

Which failure is suited to a retry?

A. A one-off RateLimitError that may clear on retry
B. A missing API key in the server's configuration
C. A task the worker fundamentally can't do at all
D. A database schema change that breaks every query

Answer: A

Explanation: Temporary failures often succeed on retry; permanent ones don't.

### SDK - MCQ - 8.40
Topic: Worker Failures and Multi-Agent Recovery

Why label results that came from a fallback agent?

A. Labels make the fallback agent run faster on later requests
B. The SDK requires a label on every result it returns
C. Fallback results can't be shown to users without a label
D. Their quality may differ, and readers should know about it

Answer: D

Explanation: Transparency lets downstream agents and users weigh the result.

### SDK - MCQ - 8.41
Topic: Worker Failures and Multi-Agent Recovery

The eligibility checker fails in a scholarship pipeline after retries. What should happen?

A. Continue and approve the application anyway
B. Stop the task and escalate it to a person
C. Use the letter writer's opinion instead of it
D. Return an empty decision marked as complete

Answer: B

Explanation: An essential input is missing, so the decision can't be made safely.

### SDK - MCQ - 8.42
Topic: Worker Failures and Multi-Agent Recovery

What is 'silent failure propagation'?

A. A failure that is logged but never retried by the system
B. An error message passed on as if it were valid data
C. A worker that runs so quietly nobody notices it
D. An escalation that is made without a ticket number

Answer: B

Explanation: Downstream agents then build answers on the error text.

### SDK - MCQ - 8.43
Topic: Designing Reliable Multi-Agent Systems

What usually causes a handoff loop?

A. Too few tools on each specialist, so they can't finish tasks
B. Using structured outputs between the pipeline stages
C. Running several agents in parallel at the same time
D. Overlapping jobs, or agents bouncing requests back and forth

Answer: D

Explanation: Clear, non-overlapping descriptions and instructions to answer or decline prevent loops.

### SDK - MCQ - 8.44
Topic: Designing Reliable Multi-Agent Systems

What is the 'telephone game' anti-pattern?

A. Agents calling each other through a telephony tool, one by one
B. Far too many agents all answering the same user at once
C. Users being transferred between agents far too often
D. Details drift as each agent paraphrases the last in free text

Answer: D

Explanation: Structured outputs between stages stop details changing.

### SDK - MCQ - 8.45
Topic: Multi-Agent System Fundamentals

Where should facts that every agent's code relies on, like user ID and permissions, live?

A. In each agent's instructions, repeated for safety
B. In the first message the user typed
C. In the shared run context, passed to every tool
D. In the trace metadata attached to each run

Answer: C

Explanation: The run context is shared by all agents and controlled by code.

### SDK - MCQ - 8.46
Topic: Designing Reliable Multi-Agent Systems

How does A2A differ from MCP?

A. A2A is simply an older name for the same MCP protocol
B. A2A links agents to agents; MCP links agents to tools and data
C. MCP only works between different organisations, A2A within one app
D. A2A is only used for voice agents and live phone calls

Answer: B

Explanation: MCP is for tools and data; A2A for collaboration between independent agents.

### SDK - MCQ - 8.47
Topic: Overview of Agent Development Frameworks

Which framework centres on explicit graphs of nodes and edges with shared state?

A. CrewAI, which organises agents into crews with roles
B. LangGraph, which models work as graphs of nodes
C. Agno, a lightweight framework formerly named Phidata
D. OpenAI Agents SDK, built around agents and handoffs

Answer: B

Explanation: LangGraph builds workflows as graphs.

### SDK - MCQ - 8.48
Topic: Overview of Agent Development Frameworks

Which framework models work as crews of role-playing agents?

A. LangGraph, which builds explicit graphs of nodes
B. Google ADK, Google's toolkit for building agents
C. CrewAI, which runs crews of role-playing agents
D. OpenAI Agents SDK, built around agents and handoffs

Answer: C

Explanation: CrewAI uses agents with roles, goals and tasks.

### SDK - MCQ - 8.49
Topic: Overview of Agent Development Frameworks

What usually matters most when a team chooses a framework in practice?

A. Which framework has the longest and most descriptive name
B. Which was released most recently
C. Which has the most GitHub stars this week
D. What the organisation already uses and knows

Answer: D

Explanation: Shared expertise and existing tooling often outweigh small differences.

### SDK - MCQ - 8.50
Topic: Overview of Agent Development Frameworks

A 'session' in this SDK might be called what in other frameworks?

A. A guardrail, which checks inputs and outputs for safety
B. A thread, memory or checkpoint in other frameworks
C. A tool function that the model is able to call
D. A handoff that passes control to another agent

Answer: B

Explanation: Concepts carry across frameworks under different names.
