# Unit 2: Foundations of AI Agents

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 2.1
Topic: Introduction to Agentic AI

What most clearly separates an agentic application from a conventional LLM application?

A. It uses a larger and more expensive model
B. It always runs from start to finish with no person involved at any point
C. It writes longer and more detailed answers
D. The model decides the next action based on what it observes

Answer: D

Explanation: In an agent the model chooses actions while the task runs and adapts to what it observes, instead of following a path fixed in code.

### SDK - MCQ - 2.2
Topic: Introduction to Agentic AI

An agent uses a flight-search tool and gets back 'no seats available today'. In agent terms, that message is:

A. A goal
B. An instruction
C. An observation
D. A level of autonomy

Answer: C

Explanation: An observation is what comes back after an action, and the agent uses it to decide what to do next.

### SDK - MCQ - 2.3
Topic: Introduction to Agentic AI

A bank wants an agent to handle card disputes. Disputes over ₹10,000 start legal steps that are hard to reverse. Which setup fits best?

A. Fully autonomous for every dispute, whatever the amount
B. Suggest only, and never let the agent touch the dispute system at all
C. Let each customer choose the level
D. Handle small disputes, and get a person's approval above ₹10,000

Answer: D

Explanation: Matching autonomy to risk means the agent handles routine, reversible cases while costly or irreversible ones get human approval.

### SDK - MCQ - 2.4
Topic: Agent Execution Patterns

Which task is the weakest case for building an agent?

A. Investigating why last night's data pipeline failed and what changed upstream
B. Booking a room that suits five people's calendars
C. Converting every uploaded invoice into the same fixed format
D. Fixing a failing unit test

Answer: C

Explanation: Converting each invoice follows identical steps every time, so an ordinary program with a model call per document is simpler and more predictable.

### SDK - MCQ - 2.5
Topic: Introduction to Agentic AI

A college assistant explains the hostel refund policy in a paragraph. A second assistant looks up the student's booking and starts the refund. What does the second one add?

A. A larger context window
B. A higher temperature setting
C. A longer set of instructions with many more examples of policies
D. The ability to take actions through tools

Answer: D

Explanation: Taking actions with tools, and reacting to their results, is what turns an answering assistant into an agent.

### SDK - MCQ - 2.6
Topic: Introduction to Agentic AI

An agent keeps retrying the same failed search exactly as before. Which of the four core ideas is it failing to use?

A. Feedback
B. Goal
C. Actions
D. Its ability to use tools at all

Answer: A

Explanation: Feedback means using observations to adjust the next step; repeating an identical failed action ignores what it observed.

### SDK - MCQ - 2.7
Topic: Introduction to Agentic AI

Klarna's AI assistant handled about two-thirds of customer chats, yet the company later brought more human agents back. What is the most reasonable lesson?

A. AI agents do not work for customer service and should be removed wherever they are used
B. Klarna's assistant was switched off completely
C. Customers always prefer chatbots to people
D. Agents handle routine work well, but some work is better left to people

Answer: D

Explanation: Agents can take on a large share of routine requests, and a key design question is which parts to keep for people.

### SDK - MCQ - 2.8
Topic: Introduction to Agentic AI

A grading tool must give exactly the same output for the same input every time, for audit reasons. What does this suggest?

A. Use a fully autonomous agent
B. Use as many agents as possible so they can check each other
C. Prefer a fixed program with well-placed model calls
D. Raise the temperature

Answer: C

Explanation: When identical, auditable behaviour is required, a fixed program is easier to keep predictable than a model-driven agent.

### SDK - MCQ - 2.9
Topic: Anatomy of an AI Agent

In a typical agent, who actually runs a tool such as create_refund?

A. The language model itself, running the function inside the provider's own servers
B. The user, by clicking a button
C. The tool description, automatically
D. The application's code, after the model asks for it

Answer: D

Explanation: The model only produces a request naming the tool and inputs; the application runs the function and returns the result.

### SDK - MCQ - 2.10
Topic: Anatomy of an AI Agent

A long chat is trimmed to fit the context window, and the agent refunds the same order twice. Which fix addresses the root cause?

A. Track refund_issued in the app's state and check it before refunding
B. Use a model with a larger context window
C. Add a line to the instructions asking the model to be more careful about refunding twice
D. Shorten the tool descriptions

Answer: A

Explanation: Facts that must never be forgotten belong in state that code checks, not only in conversation text that can be trimmed.

### SDK - MCQ - 2.11
Topic: Introduction to Agentic AI

Which of these is a write tool?

A. get_weather(city, date, units)
B. search_docs(query, filters, top_k, include_snippets)
C. send_email(to, subject, body)
D. get_order(order_id)

Answer: C

Explanation: send_email changes the outside world, because an email is actually delivered, so it is a write tool and needs more care.

### SDK - MCQ - 2.12
Topic: Introduction to Agentic AI

What is the main job of a maximum step limit in the execution loop?

A. To make the model think harder and longer on each individual step of the run
B. To limit how long tool descriptions can be
C. To stop runs that never reach a final answer
D. To choose which model to call next

Answer: C

Explanation: A step limit guarantees the loop ends even if the model never produces a final answer.

### SDK - MCQ - 2.13
Topic: Anatomy of an AI Agent

An agent keeps calling the wrong tool. The tool code is fine. Which part should you look at first?

A. The environment
B. The tool descriptions and the instructions
C. The amount of state stored
D. The size of the model's vocabulary of tokens

Answer: B

Explanation: The model chooses tools only from their names, descriptions and the instructions, so unclear wording there is the usual cause.

### SDK - MCQ - 2.14
Topic: Anatomy of an AI Agent

Between reading an order and refunding it, the warehouse finds the missing item. What does this show about the environment?

A. It can change on its own, so important facts should be checked again before acting
B. The environment never changes during a run
C. The model controls the warehouse
D. Tools always return perfectly live data, so nothing in the environment ever needs to be checked a second time

Answer: A

Explanation: The environment changes independently of the agent, which is why careful agents re-check key facts before irreversible actions.

### SDK - MCQ - 2.15
Topic: Anatomy of an AI Agent

Where does the model 'see' the result of a tool it asked for?

A. In the application's database
B. In the context of its next call
C. In its parameters, after retraining
D. It never sees tool results

Answer: B

Explanation: The application adds each tool result to the context, so the model reads it on its next call.

### SDK - MCQ - 2.16
Topic: Anatomy of an AI Agent

Which item is state rather than context?

A. The user's latest message sent on this call
B. A counter of how many retries the app has made, stored in its database
C. The tool descriptions that are included in this particular request to the model
D. The instructions sent with this request

Answer: B

Explanation: State is what the application stores across calls; the other items are what is sent to the model on a particular call.

### SDK - MCQ - 2.17
Topic: Introduction to Agentic AI

What problem does ReAct mainly solve compared with reasoning alone?

A. It bases the reasoning on real observations from tools
B. It lets the model skip reasoning entirely
C. It guarantees the model never makes factual or reasoning mistakes
D. It removes the need for any instructions

Answer: A

Explanation: By alternating thoughts with tool use, the model checks facts in the world instead of inventing them.

### SDK - MCQ - 2.18
Topic: Introduction to Agentic AI

The user writes 'My budget is ₹40,000, suggest a laptop.' Should the agent use a tool to find the budget?

A. No, the budget is already in what the model can see
B. Yes, an agent should always check everything users say by calling a tool first
C. Yes, but only after answering
D. No, agents should never use tools for shopping

Answer: A

Explanation: Information already in the context needs no tool; using one would waste a step and add cost.

### SDK - MCQ - 2.19
Topic: Agent Execution Patterns

Which termination condition is enforced by the application's code rather than chosen by the model?

A. Giving a final answer
B. Using a submit_report tool
C. Returning a structured result that matches the required output format exactly
D. Reaching the maximum number of steps

Answer: D

Explanation: A step limit is a safety rule the code enforces, whether or not the model thinks it is done.

### SDK - MCQ - 2.20
Topic: Introduction to Agentic AI

A weather tool returns 'service unavailable'. What is the most ReAct-like response?

A. Answer using the weather the model remembers from training
B. End the run immediately with an error
C. Ignore the message and repeat the previous thought
D. Reason about the failure, then retry or use another source

Answer: D

Explanation: Observations, including errors, feed the next thought; a good agent adapts by retrying, switching tools or asking the user.

### SDK - MCQ - 2.21
Topic: Agent Execution Patterns

An agent checks the weather, sees it is fine, and immediately says 'go ahead with the outdoor run' without checking air quality. What went wrong?

A. The weather tool returned wrong data, which led the agent to the wrong answer
B. It stopped before gathering the facts the goal needed
C. Its temperature setting was too low
D. It used too many tools

Answer: B

Explanation: Answering early on partial evidence produces confident but poorly supported answers; the goal required air quality too.

### SDK - MCQ - 2.22
Topic: Agent Execution Patterns

Why can modern agents look up the weather and the air quality in one step instead of two?

A. They skip the observation stage
B. Weather and air quality always come from one combined tool, so only one call is needed
C. They guess one of the two values
D. Many models can request several independent tool calls at once

Answer: D

Explanation: When facts don't depend on each other, many models can request several tool calls together, which saves a whole cycle.

### SDK - MCQ - 2.23
Topic: Introduction to Agentic AI

In a text-based ReAct loop, the model writes 'Action: book_cab[Pune]' but no such tool exists. What should the loop do?

A. Crash the program
B. Silently skip the unknown action and end the run without telling the model anything
C. Return an observation saying the tool is unknown, so the model can adjust
D. Call a random tool instead

Answer: C

Explanation: Turning the mistake into an observation lets the model see the problem and choose a valid action.

### SDK - MCQ - 2.24
Topic: Introduction to Agentic AI

A good split of responsibilities for ending a run is:

A. The model decides when the task is complete, the code limits how long the run can go on
B. The code decides when the task is complete, the model limits the run's length
C. The user decides both when the task is complete and how long the run is allowed to go on
D. Neither; runs end on their own

Answer: A

Explanation: The model judges completion, while code-level limits on steps, time and budget protect against runs that never finish.

### SDK - MCQ - 2.25
Topic: Planning, Reflection and Verification

In the phone-price report, which pair of subtasks can run at the same time?

A. Collect prices and collect specifications
B. Build the table and write the recommendation
C. Confirm the models and collect prices
D. Check figures and write the recommendation

Answer: A

Explanation: Collecting prices and collecting specifications both depend only on confirming the models, not on each other.

### SDK - MCQ - 2.26
Topic: Planning, Reflection and Verification

When does plan-and-execute have a clear advantage over a step-by-step agent?

A. Very short tasks needing a single lookup
B. Tasks where no tools are available
C. Tasks where the answer must arrive in well under a second, such as autocomplete in a search box
D. Long, multi-part tasks that risk losing track of the goal

Answer: D

Explanation: An explicit plan keeps long tasks organised and visible, which is where step-by-step agents tend to drift.

### SDK - MCQ - 2.27
Topic: Planning, Reflection and Verification

Why does self-reflection often fail to fix reasoning errors?

A. Models cannot read their own earlier output once it has been generated
B. The critic shares the same blind spots as the author
C. Reflection is not allowed by most services
D. Critiques always make answers shorter

Answer: B

Explanation: Without outside feedback, the same model reviewing its own reasoning tends to miss the mistakes it made the first time.

### SDK - MCQ - 2.28
Topic: Introduction to Agentic AI

With q₀ = 60 and r = 0.5, what is the quality after two rounds of reflection?

A. 80
B. 90
C. 95
D. 70

Answer: B

Explanation: q₂ = 100 − (100 − 60) × 0.5² = 100 − 40 × 0.25 = 90.

### SDK - MCQ - 2.29
Topic: Planning, Reflection and Verification

A step in a plan fails because a website is down. What is the best replanning choice?

A. Fill in the missing value from what the model remembers, so the plan can keep moving
B. Abandon the whole task
C. Retry after a short wait, and mark the value unavailable if it still fails
D. Skip checking for the rest of the plan

Answer: C

Explanation: A failure should change the affected step, keeping the data based on real sources rather than guesses.

### SDK - MCQ - 2.30
Topic: Planning, Reflection and Verification

A coding agent's self-review keeps saying the code is fine, but the tests fail. What would improve its reflection most?

A. Feed the actual test results into the critique
B. Ask it to review the code again more carefully, paying extra attention this time
C. Lower the temperature
D. Use a longer prompt

Answer: A

Explanation: Reflection works best when anchored to concrete outside evidence, such as real test failures.

### SDK - MCQ - 2.31
Topic: Planning, Reflection and Verification

Which check is verification rather than reflection?

A. The model rereads its draft and rewrites it
B. Code confirms that every price in the table is a positive number that matches its source
C. The model is asked to 'think again' about its draft, then rewrite any part that it now believes might be wrong
D. The model rates its own confidence

Answer: B

Explanation: Verification relies on evidence outside the model's own judgement, such as code checks against sources.

### SDK - MCQ - 2.32
Topic: Planning, Reflection and Verification

Each reflection round costs the same, but gains keep shrinking. What should a well-designed agent do?

A. Always run ten rounds
B. Never reflect at all, under any circumstances or for any task
C. Stop once the next round's gain is worth less than its cost
D. Run rounds until the model says it is perfect

Answer: C

Explanation: Because gains shrink geometrically while cost stays flat, the best point to stop is where extra quality no longer pays for itself.

### SDK - MCQ - 2.33
Topic: Agentic System Architectures

A system classifies each support ticket with a model, then code sends it to one of three prompts based on the label. What is it?

A. A workflow
B. A multi-agent system
C. A single agent with tools
D. A single model call

Answer: A

Explanation: The path is decided by code (route by label), with model calls inside each branch, which makes it a workflow.

### SDK - MCQ - 2.34
Topic: Agentic System Architectures

Which is the strongest sign that one agent should be split into several?

A. Responses take more than two seconds
B. The instructions have grown longer than a single paragraph of text
C. The agent uses more than one tool
D. Different parts of the job need different permissions and tools

Answer: D

Explanation: Separate permissions and toolsets are a natural boundary; splitting keeps each agent focused and limits what any one agent can reach.

### SDK - MCQ - 2.35
Topic: Agentic System Architectures

What is the main cost of model-driven control compared with deterministic control?

A. It cannot use tools
B. It requires a much larger context window and a more expensive model
C. It only works with one provider
D. The path, cost and response time become less predictable

Answer: D

Explanation: When the model decides the steps, runs can take different paths, making cost, timing and behaviour harder to predict.

### SDK - MCQ - 2.36
Topic: Agentic System Architectures

Anthropic reported that its multi-agent research system used about 15 times the tokens of a chat. What does that imply?

A. Use them when the task is valuable and splits into parallel parts
B. Multi-agent systems should never be used
C. Token use does not matter for agents
D. Always use the cheapest model available for every agent in the system, whatever the task

Answer: A

Explanation: Multi-agent designs can improve results, but their cost is only justified for valuable tasks that genuinely benefit from parallel specialists.

### SDK - MCQ - 2.37
Topic: Agentic System Architectures

In the hand-off pattern, what happens when the front-desk agent passes a billing question to the billing agent?

A. The front desk keeps control and waits for a summary
B. Both agents answer the user at once
C. The question is sent back to the user
D. The billing agent takes over the conversation

Answer: D

Explanation: A hand-off transfers control: the specialist takes over the conversation from that point.

### SDK - MCQ - 2.38
Topic: Agentic System Architectures

A team starts with a five-agent system for a task that one prompt could handle. What is the main problem?

A. Five agents is too few
B. It adds cost, delay and failure points without any benefit
C. Multi-agent systems cannot use tools
D. It makes testing easier than necessary, so bugs are found too early in development

Answer: B

Explanation: Starting higher on the ladder than the task needs adds complexity and cost with nothing gained.

### SDK - MCQ - 2.39
Topic: Agentic System Architectures

A bank assistant logs users in with fixed code, lets an agent answer open questions, and sends all transfers through a fixed approval step. This design is:

A. Fully model-driven, because an agent is involved somewhere in the system
B. A hybrid of deterministic and model-driven control
C. A single model call
D. A chain

Answer: B

Explanation: Mixing fixed code paths with model-driven parts, chosen by risk, is a hybrid design.

### SDK - MCQ - 2.40
Topic: Introduction to Agentic AI

Why is a single agent usually tried before a multi-agent system?

A. Single agents cannot fail
B. Multi-agent systems are not supported by SDKs
C. It is simpler to build, debug and test, and often good enough
D. Single agents are always more accurate than any system with several agents

Answer: C

Explanation: A single agent with good tools covers a lot of ground and is far easier to work with; extra agents should be added only when needed.

### SDK - MCQ - 2.41
Topic: Limitations and Failure Modes of Agents

Each step of a 12-step task succeeds 90% of the time. Roughly how often does the whole task succeed?

A. About 90%
B. About 75%
C. About 28%
D. About 50%

Answer: C

Explanation: Task success is p to the power n: 0.9¹² ≈ 0.28.

### SDK - MCQ - 2.42
Topic: Limitations and Failure Modes of Agents

Which guard most directly stops an agent from repeatedly searching with the same query?

A. A larger context window
B. A repeat detector on identical tool calls
C. A longer, more detailed system prompt telling the agent not to repeat itself
D. Streaming the response

Answer: B

Explanation: Detecting identical repeated calls catches exactly this loop and stops it early.

### SDK - MCQ - 2.43
Topic: Introduction to Agentic AI

An agent keeps using search_orders when it already has the order ID. What is the best first fix?

A. Rewrite the tool descriptions to say when to use each one
B. Switch to a bigger model
C. Remove the get_order tool so the model only has one way to look up orders
D. Increase the step limit

Answer: A

Explanation: Wrong tool choice usually comes from unclear descriptions; saying when each tool applies removes the confusion.

### SDK - MCQ - 2.44
Topic: Limitations and Failure Modes of Agents

What lesson does the 2025 production-database deletion incident teach?

A. Coding agents should never be used
B. Instructions alone don't stop harmful actions; limit access in the design
C. Code freezes are unnecessary with AI agents
D. Production databases need much larger context windows than test databases do

Answer: B

Explanation: The agent had permission to change the live database and only an instruction stood in the way; access limits and approvals are design-level protections.

### SDK - MCQ - 2.45
Topic: Limitations and Failure Modes of Agents

Late in a long run, an agent forgets a rule from its instructions. What is this called?

A. Compounding error
B. A runaway loop
C. Context drift
D. Tool misuse

Answer: C

Explanation: Context drift is the gradual loss of focus as the original goal and rules get buried under a growing context.

### SDK - MCQ - 2.46
Topic: Limitations and Failure Modes of Agents

Why does each step of a long agent run usually cost more than the step before?

A. The provider raises prices over time
B. The model gets slower as it tires during a long run, so each step takes more compute
C. Each step resends the growing history
D. Tools charge more on later calls

Answer: C

Explanation: Every step includes the whole history so far, so input tokens, and therefore cost, grow with each step.

### SDK - MCQ - 2.47
Topic: Limitations and Failure Modes of Agents

A check catches 80% of failed steps and retries them. What does this mainly improve?

A. The effective success rate of each step
B. The number of steps
C. The size of the context window
D. The model's knowledge cutoff, which moves forward with every retry it makes

Answer: A

Explanation: Catching and retrying failures raises the effective per-step success rate, which compounds into much higher task success.

### SDK - MCQ - 2.48
Topic: Limitations and Failure Modes of Agents

An agent with permission to issue refunds is about to refund ₹80,000 on an order worth ₹800. Which design choice would have stopped it most reliably?

A. A politely worded instruction asking the agent to be careful with large refunds
B. A code check that refund amounts cannot exceed the order value
C. A higher temperature
D. A longer context window

Answer: B

Explanation: Checking tool inputs in code enforces limits regardless of what the model decides.
