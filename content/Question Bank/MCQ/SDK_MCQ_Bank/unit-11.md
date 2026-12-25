# Unit 11: Reliability and User Experience

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 11.1
Topic: Agent Reliability and Failure Recovery

Which failure is transient?

A. 401 Incorrect API key provided, returned for every request the agent makes
B. 404 No order found with that ID
C. 400 Bad Request: date must be YYYY-MM-DD
D. 503 Service Unavailable from a busy server

Answer: D

Explanation: A busy server may well succeed shortly; the others will fail again.

### SDK - MCQ - 11.2
Topic: Agent Reliability and Failure Recovery

Why is retrying immediately often the worst strategy?

A. It adds load to an already overloaded service
B. Immediate retries are blocked by Python's asyncio library for safety reasons
C. It always costs more tokens
D. It never succeeds

Answer: A

Explanation: Backing off gives the service time to recover.

### SDK - MCQ - 11.3
Topic: Agent Reliability and Failure Recovery

What does exponential backoff do?

A. Retries the request exactly once and then gives up whatever the error was
B. Waits longer after each failure, e.g. 1, 2, 4, 8 seconds
C. Sends requests to several servers at once
D. Doubles the request's size

Answer: B

Explanation: Growing waits reduce pressure on a struggling service.

### SDK - MCQ - 11.4
Topic: Agent Reliability and Failure Recovery

Why add jitter to backoff delays?

A. Jitter makes every retry succeed on its very first attempt, however busy the server is
B. So many clients don't retry in lockstep at the same moment
C. To make logs easier to read
D. To encrypt requests

Answer: B

Explanation: Random variation spreads retries out.

### SDK - MCQ - 11.5
Topic: Agent Reliability and Failure Recovery

What two limits should every retry strategy have?

A. A limit on the model's temperature and a limit on the length of the instructions
B. A minimum cost and a maximum cost
C. A maximum number of attempts and an overall time budget
D. A limit on users and a limit on tools

Answer: C

Explanation: Without them, a user may wait a long time for an agent quietly retrying.

### SDK - MCQ - 11.6
Topic: Agent Reliability and Failure Recovery

Should you retry 'insufficient_quota' (429)?

A. No, it is a billing problem that retrying won't fix
B. Yes, because every 429 error is a rate limit that clears itself after a short wait
C. Yes, but only once
D. Only with jitter

Answer: A

Explanation: It looks like a rate limit but needs a billing fix.

### SDK - MCQ - 11.7
Topic: Agent Reliability and Failure Recovery

What is a fallback tool?

A. An alternative source used when the primary one fails, labelled as such
B. A tool that the model calls first, before trying any of the other tools available
C. A tool that deletes failed results
D. A backup copy of the agent's instructions

Answer: A

Explanation: For example, the published timetable when live status is down.

### SDK - MCQ - 11.8
Topic: Agent Reliability and Failure Recovery

What is graceful degradation?

A. Slowly reducing the model's quality over time to save money on long conversations
B. Failing the whole task when any part fails
C. Hiding errors from users
D. Delivering the parts that worked, clearly marking what is missing

Answer: D

Explanation: Partial, honest answers are better than complete-looking invented ones.

### SDK - MCQ - 11.9
Topic: Agent Reliability and Failure Recovery

Which degraded answer is acceptable?

A. A complete itinerary in which the missing hotel prices have been filled in with estimates
B. No answer at all
C. Train options, plus 'hotel prices are temporarily unavailable'
D. An error code with no explanation

Answer: C

Explanation: It delivers what worked and says plainly what didn't.

### SDK - MCQ - 11.10
Topic: Agent Reliability and Failure Recovery

Which part of retrying does ModelSettings(retry=...) cover?

A. Retries for every tool, MCP server and external API that the agent uses in a run
B. Retries for user messages
C. Retries for model calls
D. Retries for guardrails

Answer: C

Explanation: Your tools and external APIs still need their own strategy.

### SDK - MCQ - 11.11
Topic: Agent Reliability and Failure Recovery

Why can a retry after a timeout cause a double refund?

A. The first request may have succeeded, with only the response lost
B. Timeouts always cause the payment service to process every request at least twice
C. Refund tools can't be retried
D. The model doubles the amount

Answer: A

Explanation: The agent can't tell whether the timed-out request worked.

### SDK - MCQ - 11.12
Topic: Idempotency and Recoverable Operations

Which operation is naturally idempotent?

A. send_sms(phone, text), which sends a message to the phone every time it is called
B. issue_refund(order, amount)
C. set_preferred_language(user, 'Telugu')
D. create_ticket(summary)

Answer: C

Explanation: Setting a value to the same value again has no further effect.

### SDK - MCQ - 11.13
Topic: Idempotency and Recoverable Operations

What does an idempotency key identify?

A. Each individual attempt, so that every retry gets its own new and unique key
B. The intended action, reused on every retry
C. The user's password
D. The model version

Answer: B

Explanation: The same key on every attempt lets the service recognise duplicates.

### SDK - MCQ - 11.14
Topic: Idempotency and Recoverable Operations

What does a service do when it receives an idempotency key it has already processed?

A. Performs the action again, but marks the new record as a duplicate for later review
B. Returns the original result without repeating the action
C. Raises an error and stops
D. Deletes the original action

Answer: B

Explanation: That is what makes retries safe.

### SDK - MCQ - 11.15
Topic: Idempotency and Recoverable Operations

Why should a database constraint make idempotency keys unique?

A. It protects against two attempts arriving at exactly the same moment
B. Unique constraints make every database query noticeably faster for all the tables
C. It encrypts the key
D. It's required by Python

Answer: A

Explanation: A check-then-insert can race; a unique constraint can't.

### SDK - MCQ - 11.16
Topic: Idempotency and Recoverable Operations

What is an execution checkpoint?

A. A guardrail that checks each tool call's arguments before the tool is allowed to run
B. A breakpoint in a debugger
C. A model's reasoning summary
D. A record of progress so a restarted task can skip completed work

Answer: D

Explanation: Checkpoints let long tasks resume rather than repeat.

### SDK - MCQ - 11.17
Topic: Idempotency and Recoverable Operations

A booking succeeded but the payment then failed. Undoing the booking is called what?

A. Compensation
B. Resuming the task from the last checkpoint that was saved before the booking
C. Idempotency
D. Graceful degradation

Answer: A

Explanation: Compensating actions undo completed steps.

### SDK - MCQ - 11.18
Topic: Idempotency and Recoverable Operations

Why do agents make duplicate side effects more likely than ordinary software?

A. Agents always run every single tool twice by default, to double-check the results
B. The model may call the same tool again if unsure the first call worked
C. Agents can't use databases
D. Models can't count

Answer: B

Explanation: Retries can come from your code and from the model itself.

### SDK - MCQ - 11.19
Topic: Idempotency and Recoverable Operations

Which key is a good idempotency key for a refund?

A. A new random value generated for every attempt, so that no two requests ever match
B. The current time in seconds
C. The user's name
D. A hash of order ID, item and reason, created once and reused

Answer: D

Explanation: It identifies the action, not the attempt.

### SDK - MCQ - 11.20
Topic: Idempotency and Recoverable Operations

What must every recovery choice (resume, compensate, report) know?

A. Exactly which steps were already completed
B. The exact wording that the user typed in their very first message to the agent
C. The model's temperature
D. The user's browser

Answer: A

Explanation: Progress records make recovery possible.

### SDK - MCQ - 11.21
Topic: Progress Visibility and User Feedback

Why does progress visibility matter more for agents than for most software?

A. Agents are not allowed to answer any question in less than ten seconds
B. Agents can't stream text
C. Agents take longer, vary in time, and act on the user's behalf
D. Users never wait for software

Answer: C

Explanation: Seeing what is happening makes waits feel purposeful and lets users catch mistakes.

### SDK - MCQ - 11.22
Topic: Progress Visibility and User Feedback

Which streamed event best drives a 'Checking your order...' status line?

A. The raw text deltas that make up the final answer as the model writes it
B. A run_item_stream_event named tool_called
C. The final_output
D. agent_updated_stream_event only

Answer: B

Explanation: Tool-called events mark the start of each tool.

### SDK - MCQ - 11.23
Topic: Progress Visibility and User Feedback

Why map tool names to friendly descriptions?

A. Tool names can't be shown to users for legal reasons in most countries
B. Raw names like get_order mean little to users
C. It makes tools run faster
D. The SDK requires it

Answer: B

Explanation: Status should be meaningful to the person watching.

### SDK - MCQ - 11.24
Topic: Agent Reliability and Failure Recovery

For a 20-minute batch task, what should hold its status?

A. A task record in your application that any page can read
B. Only the browser tab that started it, so that the status disappears when it closes
C. The model's memory
D. The trace dashboard only

Answer: A

Explanation: Users leave; the status must outlive the page.

### SDK - MCQ - 11.25
Topic: Agent Reliability and Failure Recovery

Which status fits a task paused for a finance officer's decision?

A. Waiting for approval
B. Failed, since the agent was not able to finish the task on its own
C. Completed
D. Queued

Answer: A

Explanation: Users should know the task is paused, and why.

### SDK - MCQ - 11.26
Topic: Progress Visibility and User Feedback

Which error message is best for users?

A. 'httpx.ConnectTimeout: the request timed out after 8.0s while connecting to the courier tracking API at port 443'
B. 'Error'
C. 'Something went wrong'
D. 'I couldn't reach the courier's system just now. Try again in a few minutes, or I can raise a ticket.'

Answer: D

Explanation: Plain language with a next step.

### SDK - MCQ - 11.27
Topic: Agent Reliability and Failure Recovery

An answer relies on the published timetable because live status is down. What should the agent do?

A. Present it as live status, so that the user isn't confused by technical details
B. Refuse to answer
C. Say it is scheduled data and live status is unavailable
D. Hide the timetable

Answer: C

Explanation: Honest uncertainty helps users judge the answer.

### SDK - MCQ - 11.28
Topic: Progress Visibility and User Feedback

A task finished but the receipt email failed. What should the final status say?

A. 'Done! Everything is complete', since the main part of the task worked correctly
B. Failed
C. Nothing
D. Completed with issues: refund issued, email not sent

Answer: D

Explanation: Claiming full success hides a real problem.

### SDK - MCQ - 11.29
Topic: Progress Visibility and User Feedback

What makes a good completion notification?

A. A long technical log of every single tool call and result in the whole run
B. Just the word 'Done'
C. What finished, the key outcome and where to see details
D. The model's reasoning

Answer: C

Explanation: Users should learn the outcome at a glance.

### SDK - MCQ - 11.30
Topic: Idempotency and Recoverable Operations

Why avoid showing every internal step by default?

A. Showing steps is not technically possible with the Agents SDK's streaming events
B. Steps contain no useful information
C. It doubles the cost
D. Too much detail overwhelms users; offer it on request

Answer: D

Explanation: Summarise by default, with details available behind a link.

### SDK - MCQ - 11.31
Topic: User Control Over Long-Running Agents

What does result.cancel() do for a streamed run?

A. Undoes every action the agent has already taken in the run, including refunds
B. Pauses the run for later
C. Stops the run, so no further model calls or tools are started
D. Deletes the conversation

Answer: C

Explanation: Cancellation stops future work but can't undo past actions.

### SDK - MCQ - 11.32
Topic: User Control Over Long-Running Agents

A user presses Stop just after a refund was issued. What should the app do?

A. Tell the user the run was cancelled and therefore that nothing at all happened
B. Stop, and report that the refund had already been issued
C. Reverse the refund automatically every time
D. Restart the run

Answer: B

Explanation: Be honest about completed actions; the run's items say what happened.

### SDK - MCQ - 11.33
Topic: User Control Over Long-Running Agents

When is pausing cheap and reliable?

A. At any instant, including in the middle of a model call that is generating text
B. Only on weekends
C. Never
D. At designed boundaries: between runs, batch items or approval points

Answer: D

Explanation: Stop at the next safe boundary.

### SDK - MCQ - 11.34
Topic: User Control Over Long-Running Agents

What is user redirection?

A. Sending the user to a different website whenever the agent is unable to help with the request they made
B. Cancelling or finishing the current step and continuing with the user's new instruction
C. Changing the model mid-call
D. Handing off to a human

Answer: B

Explanation: The history is kept so valid work isn't repeated.

### SDK - MCQ - 11.35
Topic: User Control Over Long-Running Agents

Why keep the history when redirecting?

A. Completed results that are still valid don't need repeating
B. The SDK refuses to start any new run without the complete previous history
C. History makes runs cheaper in every case
D. It hides the change from the user

Answer: A

Explanation: E.g. train results stay valid when only the flight origin changes.

### SDK - MCQ - 11.36
Topic: User Control Over Long-Running Agents

The user closes the tab during a 20-minute batch task. What is sensible?

A. Cancel the task immediately, since nobody is watching it any more
B. Restart the task from the beginning
C. Continue in the background and notify when done
D. Delete the results

Answer: C

Explanation: Long tasks shouldn't depend on an open tab.

### SDK - MCQ - 11.37
Topic: User Control Over Long-Running Agents

The server restarts mid-task. What should happen?

A. Silently drop the task, since the user can always submit it again later
B. Resume from the last checkpoint or saved state
C. Start a new, unrelated task
D. Email the developer only

Answer: B

Explanation: Checkpoints make restarts recoverable.

### SDK - MCQ - 11.38
Topic: User Control Over Long-Running Agents

What is a cancellation flag?

A. A setting that permanently disables cancellation for every run of an agent
B. A model parameter
C. A guardrail type
D. A value your orchestration code checks between steps to stop work

Answer: D

Explanation: It connects a Stop button to code that halts at safe points.

### SDK - MCQ - 11.39
Topic: User Control Over Long-Running Agents

Where do most user-control mechanisms live?

A. Inside the model's weights, which learn when users want to stop or change course
B. In your application, using the SDK's cancel, state and limits
C. In the user's browser only
D. In the tracing dashboard

Answer: B

Explanation: The SDK provides building blocks; your app wires them up.

### SDK - MCQ - 11.40
Topic: User Control Over Long-Running Agents

A new user message arrives while the agent is still working. Which is a sensible design?

A. Queue it, or cancel and restart with both messages
B. Ignore the new message completely until the user sends it again later on
C. Run two agents on the same session at once
D. Discard the earlier message

Answer: A

Explanation: Either approach gives a defined outcome.

### SDK - MCQ - 11.41
Topic: Agent Reliability and Failure Recovery

Why is a model's answer to 'why did you do that?' not a reliable explanation?

A. It is generated text, not a record of what actually happened
B. Models are not allowed to explain their decisions to users under most policies
C. It is always too short
D. It reveals the API key

Answer: A

Explanation: Explanations should come from records.

### SDK - MCQ - 11.42
Topic: Explaining Agent Actions and Outcomes

What is an observable execution summary built from?

A. The model's private reasoning text, which shows exactly how it reached the answer
B. The user's message
C. The agent's name
D. The run's recorded items: tool calls and results

Answer: D

Explanation: Records can't claim actions that didn't happen.

### SDK - MCQ - 11.43
Topic: Explaining Agent Actions and Outcomes

Why keep a dedicated audit table for payments, even with tracing?

A. Traces don't record tool calls at all, so they can't show what happened in a run
B. Traces may be sampled, expire or exclude sensitive data
C. Audit tables are faster than traces
D. The SDK forbids tracing payments

Answer: B

Explanation: Consequential actions need a durable, complete record.

### SDK - MCQ - 11.44
Topic: Explaining Agent Actions and Outcomes

How do you get accurate citations from an agent?

A. Have tools return source details and cite only those
B. Ask the model to cite whatever sources it remembers from its training data
C. Add a random URL to each answer
D. Hide sources to avoid confusion

Answer: A

Explanation: Citations from memory may be invented.

### SDK - MCQ - 11.45
Topic: Explaining Agent Actions and Outcomes

Which is part of a meaningful explanation for users?

A. The complete raw text of the model's internal reasoning, exactly as it was produced
B. The trace ID only
C. Which rule applied, stated plainly
D. The temperature setting

Answer: C

Explanation: Users need what was done, the facts, the rule and any limits.

### SDK - MCQ - 11.46
Topic: Explaining Agent Actions and Outcomes

Why not show raw reasoning text as the explanation?

A. Raw reasoning is always correct, so showing it would make users too confident
B. It is too short
C. It can't be displayed in browsers
D. It may be unfaithful, messy, or contain things that shouldn't be shown

Answer: D

Explanation: Build explanations from records, facts and rules instead.

### SDK - MCQ - 11.47
Topic: Explaining Agent Actions and Outcomes

An explanation says 'I also checked your attendance' but no attendance tool was called. What is this?

A. A harmless simplification that makes the explanation easier for the student to follow
B. A citation
C. A claim of an action that never happened
D. A guardrail

Answer: C

Explanation: Explanations must match the records.

### SDK - MCQ - 11.48
Topic: Agent Reliability and Failure Recovery

Which field belongs in a tool activity record?

A. The model's opinion of the user, generated after the run has finished
B. Who the action was for, what was called, the result and when
C. The user's password
D. The full instructions

Answer: B

Explanation: Records support audits and dispute resolution.

### SDK - MCQ - 11.49
Topic: User Control Over Long-Running Agents

What does stating 'what wasn't possible, and why' add to an explanation?

A. Nothing useful at all, because users are only ever interested in what succeeded
B. It hides failures
C. It makes answers shorter
D. It sets clear expectations about limits and failures

Answer: D

Explanation: Honest limits help users decide what to do next.

### SDK - MCQ - 11.50
Topic: Explaining Agent Actions and Outcomes

Which is the most trustworthy explanation of a refund amount?

A. 'I estimated a fair amount based on what similar customers have usually received in the past'
B. 'The system decided'
C. '2 litres marked missing at Rs 34 each, refunded per policy: Rs 68 (RF-7720)'
D. 'Trust me, it's correct'

Answer: C

Explanation: Every part traces to records and a written rule.
