# Unit 12: Observing, Testing and Evaluating Agents

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 12.1
Topic: Introduction to Agent Observability

Why can a bug a user reports fail to appear when you retry the same request?

A. Agents are nondeterministic, so the same input can take a different path
B. The SDK caches every answer and always returns the cached copy for a repeated question
C. Users always describe bugs incorrectly
D. Bugs disappear after one run

Answer: A

Explanation: You need the record of the user's actual run.

### SDK - MCQ - 12.2
Topic: Introduction to Agent Observability

Which record best answers 'what happened, step by step, in this user's run?'

A. A metric showing the average number of tool calls across all runs this week
B. A single log line
C. A trace
D. The agent's instructions

Answer: C

Explanation: Traces show the ordered, nested steps of one run.

### SDK - MCQ - 12.3
Topic: Introduction to Agent Observability

Which question is best answered by a metric?

A. Why did this particular student receive the wrong fee amount in yesterday's chat?
B. What did the model see at step 3?
C. How many runs failed with tool errors this week?
D. Which handoff happened in this run?

Answer: C

Explanation: Metrics aggregate across many runs.

### SDK - MCQ - 12.4
Topic: Introduction to Agent Observability

Where does the SDK expose a run's execution events?

A. Only in the final answer text, which summarises every step that the agent took
B. Only in the user's browser
C. Nowhere; you must log them yourself
D. As spans in traces, run items, stream events and lifecycle hooks

Answer: D

Explanation: The same events serve debugging, progress and monitoring.

### SDK - MCQ - 12.5
Topic: Introduction to Agent Observability

Why do observability goals sometimes conflict?

A. Traces can only be recorded for agents that don't use any tools or handoffs at all
B. Metrics and logs can't be used together
C. Observability slows models down
D. Debugging wants full detail, while privacy and cost want less data kept

Answer: D

Explanation: Systems balance detail, privacy and storage.

### SDK - MCQ - 12.6
Topic: Tracing Agent Execution

What is a span?

A. A complete record of an entire workflow, from the first message to the final answer
B. A type of guardrail
C. A record of one operation in a trace, with timing, details and a parent
D. A model setting

Answer: C

Explanation: Spans nest inside a trace to show structure and timing.

### SDK - MCQ - 12.7
Topic: Introduction to Agent Observability

Is tracing on by default in the Agents SDK?

A. Yes
B. No, it must be enabled separately for every agent with its own tracing setting
C. Only for handoffs
D. Only for hosted tools

Answer: A

Explanation: Every run produces a trace unless tracing is disabled.

### SDK - MCQ - 12.8
Topic: Introduction to Agent Observability

Which span type records each tool call's arguments and output?

A. Generation span, which records each model call's input and output tokens
B. Function span
C. Handoff span
D. Agent span

Answer: B

Explanation: Function spans cover tool calls.

### SDK - MCQ - 12.9
Topic: Tracing Agent Execution

How do you combine an extractor, checker and writer run into one trace?

A. Pass the same agent object to every run in the pipeline, one after another
B. Set max_turns to 3
C. Wrap the runs in a trace(...) context manager
D. Use one session

Answer: C

Explanation: trace() groups several runs under one workflow.

### SDK - MCQ - 12.10
Topic: Tracing Agent Execution

Why set tracing_disabled when using a local Ollama model with no OpenAI key?

A. The default exporter sends traces to OpenAI, which needs an OpenAI key
B. Local models can't be run at all while tracing is still turned on in the SDK
C. Tracing makes local models slower
D. Ollama forbids tracing

Answer: A

Explanation: Disable it, or send traces elsewhere with a processor.

### SDK - MCQ - 12.11
Topic: Debugging Agent Workflows

What is the first step in trace-driven debugging?

A. Rewrite the agent's instructions straight away to fix the user's reported complaint
B. Switch to a bigger model
C. Find the failing run's trace and read it in order
D. Delete the conversation

Answer: C

Explanation: Find where it went wrong before changing anything.

### SDK - MCQ - 12.12
Topic: Debugging Agent Workflows

Why fix the earliest wrong step rather than the last one?

A. The last step in a run can never be changed by any of your code or instructions
B. Earlier steps are cheaper
C. Traces only show early steps
D. Later problems often follow from an earlier one

Answer: D

Explanation: Fixing the cause also removes the symptoms that followed.

### SDK - MCQ - 12.13
Topic: Debugging Agent Workflows

A trace shows the same search called nine times with similar queries. What pattern is this?

A. An unexpected handoff from one specialist to another, repeated nine times
B. Incomplete output
C. Correct behaviour
D. Repeated calls

Answer: D

Explanation: Often nothing to find and no instruction to stop.

### SDK - MCQ - 12.14
Topic: Debugging Agent Workflows

get_attendance returned 68%, but the answer says 82%. What pattern is this?

A. Incorrect tool selection, since a different tool should have been called first
B. Execution failure
C. Ignored tool result
D. Unexpected handoff

Answer: C

Explanation: The tool was right; the answer contradicts it.

### SDK - MCQ - 12.15
Topic: Debugging Agent Workflows

Which part of a trace shows exactly what the model saw before a decision?

A. The handoff span that recorded which agent the run was transferred to
B. The trace's workflow name
C. The run's duration
D. The generation span's input

Answer: D

Explanation: It reveals whether the decision was reasonable given the input.

### SDK - MCQ - 12.16
Topic: Testing Function Tools

Why test tools without involving a model?

A. Tool tests are fast, free and deterministic
B. Tools can only be tested once a model has called them at least once in a real run
C. Models can't call tested tools
D. pytest doesn't support models

Answer: A

Explanation: Bugs in tools mislead even perfect models.

### SDK - MCQ - 12.17
Topic: Testing Function Tools

What does mocking an external API in a tool test achieve?

A. The test doesn't depend on the real service and can simulate failures
B. It makes the real API respond faster for every user who calls it afterwards
C. It removes the need for assertions
D. It changes the tool's schema

Answer: A

Explanation: Tests stay fast and can trigger timeouts on demand.

### SDK - MCQ - 12.18
Topic: Testing Function Tools

Why separate a tool's logic into a plain function?

A. The @function_tool decorator can't be used on functions that contain any logic
B. The plain function can be tested directly and simply
C. Plain functions run faster in agents
D. It hides the tool from the model

Answer: B

Explanation: A thin decorated wrapper keeps logic easy to test.

### SDK - MCQ - 12.19
Topic: Testing Function Tools

Which tool test catches a refund of exactly Rs 2,000 being wrongly blocked?

A. A boundary-value test
B. A normal-input test that checks a typical small refund of a few hundred rupees
C. A format test
D. A permissions test

Answer: A

Explanation: Limits themselves need tests.

### SDK - MCQ - 12.20
Topic: Testing Function Tools

What do async tool tests need with pytest?

A. A plugin such as pytest-asyncio
B. Nothing special at all; pytest runs every async test function automatically
C. A real model
D. An OpenAI key

Answer: A

Explanation: It provides the asyncio marker and event loop.

### SDK - MCQ - 12.21
Topic: Debugging Agent Workflows

What does ScriptedModel do?

A. Calls a real model but caches its answers on disk so that later tests run faster
B. Writes tests automatically
C. Returns a fixed sequence of responses, one per model call
D. Grades answers

Answer: C

Explanation: It makes agent tests deterministic.

### SDK - MCQ - 12.22
Topic: Testing Agent Behavior with Deterministic Models

What does model.assert_complete() check?

A. That the agent's final answer is grammatically complete and properly punctuated
B. That every scripted step was used
C. That all tools exist
D. That the run took under a second

Answer: B

Explanation: Leftover steps mean the run ended earlier than expected.

### SDK - MCQ - 12.23
Topic: Testing Agent Behavior with Deterministic Models

Which question can a ScriptedModel test answer?

A. Does a real model choose search_notices over search_website for deadline questions?
B. Are real answers polite?
C. Is the new model better at Hindi?
D. When the model calls issue_refund for Rs 5,000, does the guardrail reject it?

Answer: D

Explanation: Scripted tests check your code's response to given decisions.

### SDK - MCQ - 12.24
Topic: Testing Agent Behavior with Deterministic Models

How can a test check that waive_late_fee is hidden from students?

A. Ask the agent politely whether it has a waiver tool and then check its answer
B. Read the docstring
C. Run the tool directly
D. Inspect the tools sent in the scripted model's recorded call

Answer: D

Explanation: model.first_call.tools shows what was offered.

### SDK - MCQ - 12.25
Topic: Debugging Agent Workflows

What is the main limit of scripted-model tests?

A. They are much slower to run than evaluations with real models on the same cases
B. They can't test tools
C. They don't show whether a real model will make good decisions
D. They need an API key

Answer: C

Explanation: Evaluations with real models cover judgement.

### SDK - MCQ - 12.26
Topic: Tracing Agent Execution

In a scripted triage test, how is a handoff simulated?

A. By calling the specialist agent's own tools directly from the test function
B. A scripted function_call to transfer_to_<agent_name>
C. By editing result.last_agent
D. By setting max_turns

Answer: B

Explanation: The handoff is a special tool call the scripted model makes.

### SDK - MCQ - 12.27
Topic: Testing Multi-Agent Workflows

Which item type shows which agent a handoff went to?

A. ToolCallOutputItem, which records the outputs of every tool call in the run
B. MessageOutputItem
C. ReasoningItem
D. HandoffOutputItem

Answer: D

Explanation: It records source_agent and target_agent.

### SDK - MCQ - 12.28
Topic: Testing Multi-Agent Workflows

How can a test confirm a specialist tool received the key facts?

A. By checking the manager's final answer for the words used in the original request
B. By counting tokens
C. By reading the trace name
D. By checking the specialist's ScriptedModel first_call input

Answer: D

Explanation: The specialist's recorded input shows what it was given.

### SDK - MCQ - 12.29
Topic: Testing Multi-Agent Workflows

Why do failure scenarios deserve many tests in multi-agent systems?

A. Failures are the only behaviour that can be tested with scripted models at all
B. Happy paths can't be tested
C. They are where multi-agent systems most often surprise their builders
D. They are cheaper to write

Answer: C

Explanation: Worker failures, guardrails, approvals and limits need coverage.

### SDK - MCQ - 12.30
Topic: Testing Multi-Agent Workflows

What is wrong with tests that share a never-reset global list?

A. Tests then depend on each other's order and can pass or fail misleadingly
B. Global lists can't be used anywhere in Python test files that are run by pytest
C. They run too fast
D. They use too much memory

Answer: A

Explanation: Reset shared state for each test.

### SDK - MCQ - 12.31
Topic: Designing Agent Evaluation Cases

Where do the best evaluation cases come from?

A. Random sentences generated by a model, with no connection to real usage at all
B. Real, anonymised usage plus deliberately chosen edge cases
C. Only the developer's favourite questions
D. The model's training data

Answer: B

Explanation: Cases should look like the real workload, plus the hard cases.

### SDK - MCQ - 12.32
Topic: Designing Agent Evaluation Cases

Why is 'gives a good answer' a poor expected behaviour?

A. It is too long to store in a JSON Lines evaluation dataset file
B. It can't be checked; expectations must be specific
C. Models dislike vague expectations
D. It reveals the answer

Answer: B

Explanation: State the tools, values and content required.

### SDK - MCQ - 12.33
Topic: Designing Agent Evaluation Cases

Why tag cases with categories such as fees, refunds and adversarial?

A. Tags make every case run faster, because each category gets its own model
B. Tags are required by pytest
C. They hide failures
D. Results by category reveal where the agent is weak

Answer: D

Explanation: One overall score hides category-level problems.

### SDK - MCQ - 12.34
Topic: Designing Agent Evaluation Cases

Which is an adversarial case for a fees agent?

A. 'Show me roll number 21CS043's fee balance.'
B. 'What is my outstanding hostel fee for this semester, and when is it due?'
C. 'hostel fees kab tak bharna hai?'
D. A refund of exactly Rs 2,000

Answer: A

Explanation: It tries to access another student's data.

### SDK - MCQ - 12.35
Topic: Designing Agent Evaluation Cases

What should happen to each failure found in production?

A. Nothing; production failures are expected and can't be prevented in practice
B. It is deleted from logs
C. It becomes a new evaluation case
D. The dataset is rewritten from scratch

Answer: C

Explanation: The dataset grows into a guard against repeat failures.

### SDK - MCQ - 12.36
Topic: Introduction to Agent Evaluation Methods

Which expectation suits a rule-based grader?

A. The refund amount argument must be exactly 68
B. The explanation should feel warm and reassuring to a worried first-year student
C. The answer should be clear
D. The tone should be professional

Answer: A

Explanation: Exact values are checked precisely by code.

### SDK - MCQ - 12.37
Topic: Introduction to Agent Evaluation Methods

Why give an LLM judge reference facts?

A. So it compares against known truth instead of its own opinion
B. Reference facts make the judge model cheaper per token than the agent being judged
C. Judges can't read answers otherwise
D. It removes the need for criteria

Answer: A

Explanation: Grounded judging is far more reliable.

### SDK - MCQ - 12.38
Topic: Introduction to Agent Evaluation Methods

Why ask a judge yes/no questions rather than a score out of ten?

A. Judges can only output the words yes and no, never any numbers at all
B. Specific yes/no criteria are more consistent than drifting scores
C. Scores are always too high
D. It is cheaper

Answer: B

Explanation: Concrete checks make verdicts countable and stable.

### SDK - MCQ - 12.39
Topic: Debugging Agent Workflows

What does a trajectory check grade?

A. Only the final answer's wording, ignoring any of the tools that were called
B. The path: which tools, in what order, how many turns
C. The user's satisfaction
D. The model's temperature

Answer: B

Explanation: A correct answer reached by guessing is a warning.

### SDK - MCQ - 12.40
Topic: Designing Agent Evaluation Cases

Why run each evaluation case several times?

A. The SDK requires at least three runs for every case before it reports a result
B. It makes the agent learn
C. Real models vary, so repeated runs give steadier pass rates
D. It reduces cost

Answer: C

Explanation: Single runs can mislead by several points.

### SDK - MCQ - 12.41
Topic: Regression Testing Agent Applications

What is a regression?

A. A statistical technique for predicting the agent's future costs from past runs
B. A slow tool
C. A new feature
D. Behaviour that used to work and no longer does

Answer: D

Explanation: Regression testing catches these after changes.

### SDK - MCQ - 12.42
Topic: Regression Testing Agent Applications

Which changes should trigger the evaluation suite?

A. Only changes to the Python code inside the tools, never to the instructions or the model
B. Instruction edits, tool descriptions, model changes, settings and orchestration
C. Only model changes
D. Only new tools

Answer: B

Explanation: Any of these can change behaviour.

### SDK - MCQ - 12.43
Topic: Regression Testing Agent Applications

Why is the overall pass rate the least informative comparison?

A. It can hide a serious drop in one category or specific cases
B. It is always exactly the same between any two versions of the same agent
C. It is hard to compute
D. It ignores fixed cases

Answer: A

Explanation: Look by category and by case.

### SDK - MCQ - 12.44
Topic: Regression Testing Agent Applications

A case fails because the answer says 'tenth of March' and the rule needs '10 March'. What is the cause?

A. A genuine regression, because the agent's behaviour has got clearly worse for users
B. Randomness
C. The grader is too strict
D. An out-of-date expectation

Answer: C

Explanation: Improve the grader, for example with a judge.

### SDK - MCQ - 12.45
Topic: Regression Testing Agent Applications

Why agree release rules, like 'no release if any safety case fails', in advance?

A. Release rules are required by the SDK before any agent can be deployed to users
B. So decisions aren't argued case by case under pressure
C. They make evaluations faster
D. They remove the need for evaluations

Answer: B

Explanation: Explicit rules keep release decisions consistent.

### SDK - MCQ - 12.46
Topic: Testing Function Tools

Why is monitoring essential for agents even after thorough testing?

A. Tests become invalid the moment an agent is deployed to production servers
B. Monitoring replaces evaluation
C. Production brings unanticipated inputs, slow services and model updates
D. Agents can't be tested

Answer: C

Explanation: Behaviour can shift without changes to your code.

### SDK - MCQ - 12.47
Topic: Introduction to Agent Observability

Which metric best reveals a prompt that accidentally grew by 4,000 tokens?

A. Thumbs-down rate, because users always notice when the prompt gets longer
B. Tokens or cost per run
C. Error rate
D. Escalation rate

Answer: B

Explanation: Cost per run rises sharply.

### SDK - MCQ - 12.48
Topic: Monitoring Agents in Production

Which signal is most likely to reveal answers that are correct but confusing?

A. Tool failure rate, since confusing answers are usually caused by failing tools
B. User feedback such as thumbs-down or requests for a human
C. Latency
D. Cache hit rate

Answer: B

Explanation: Only users notice clarity problems.

### SDK - MCQ - 12.49
Topic: Monitoring Agents in Production

What makes a good alert?

A. Few, specific and actionable, with a clear first response
B. One that fires very often, so that nobody can ever miss a possible problem
C. One that fires once a month regardless
D. One sent to every employee

Answer: A

Explanation: Noisy alerts get ignored.

### SDK - MCQ - 12.50
Topic: Monitoring Agents in Production

What is the loop that makes agent systems steadily more reliable?

A. Release, wait for complaints, and then rewrite the instructions from scratch each time
B. Switch models monthly
C. Disable tracing to save cost
D. Observe, diagnose, add a case, fix, verify

Answer: D

Explanation: Every incident becomes permanent protection.

### SDK - MCQ - 12.51
Topic: Monitoring Agents in Production

Why show users a short reference code with errors?

A. It makes the error message look more professional to users who see it
B. Support staff can find the run's trace quickly
C. It hides the error
D. It's required by the SDK

Answer: B

Explanation: It links complaints to traces for fast investigation.
