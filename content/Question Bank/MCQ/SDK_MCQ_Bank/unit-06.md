# Unit 6: Conversations, Sessions and Memory

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 6.1
Topic: Conversational Agent Fundamentals

Why does a chat app appear to 'remember' earlier messages?

A. The model stores every conversation in its weights after each reply
B. The model keeps a private notebook for each user on the provider's servers
C. Browsers cache the model's thoughts between requests automatically
D. The app sends the earlier conversation along with each new message

Answer: D

Explanation: Models keep nothing between calls; the application resends the history.

### SDK - MCQ - 6.2
Topic: Conversational Agent Fundamentals

Which agent is best built as stateless?

A. A hostel helpdesk chat that handles follow-up questions from students
B. A tutoring chat that adapts to what the student already knows
C. An agent that tags each incoming support email
D. An elective-change assistant that confirms before submitting changes

Answer: C

Explanation: Each email is handled independently, so earlier runs are irrelevant.

### SDK - MCQ - 6.3
Topic: Conversational Agent Fundamentals

A student's last message is 'Yes, go ahead.' Why can't a stateless agent handle it?

A. The message is too short for the model to process at all, even with history
B. Stateless agents can't call any tools in a run
C. The message must be translated before it can be processed
D. Without earlier turns, the agent can't know what 'it' refers to

Answer: D

Explanation: Follow-ups depend on earlier context to have meaning.

### SDK - MCQ - 6.4
Topic: Conversational Agent Fundamentals

Why keep tool calls and results in conversation history, not just messages?

A. They let later turns see what the agent actually did and found
B. They make the history look more complete for auditors reading it later
C. The SDK refuses to run if any tool items are missing from the input
D. They reduce the number of tokens sent on each later turn of the chat

Answer: A

Explanation: Earlier results let the agent answer follow-ups without repeating lookups and explain itself.

### SDK - MCQ - 6.5
Topic: Context Engineering for Long Conversations

Which is a cost of a stateful agent compared with a stateless one?

A. Each turn sends more tokens as the history grows
B. It can't use any tools while a conversation is in progress
C. It must use a reasoning model for every single reply
D. It can only serve one user at a time on each server

Answer: A

Explanation: Resending history makes later turns larger and more expensive.

### SDK - MCQ - 6.6
Topic: Conversational Agent Fundamentals

Which part of conversation state is best stored by the application outside the messages?

A. The exact wording of the user's first greeting message
B. Whether change request EC-2207 has been submitted
C. The assistant's polite closing sentence
D. The user's typing speed during the chat

Answer: B

Explanation: Facts the app must act on belong in structured state.

### SDK - MCQ - 6.7
Topic: Managing Conversation History Manually

What does result.to_input_list() give you?

A. Only the user's messages from the run, converted into plain strings
B. The final answer split into a list of separate sentences
C. A list of the tool definitions the agent can use
D. The original input plus all new items, ready for the next run

Answer: D

Explanation: It is the full history in input format, including tool items.

### SDK - MCQ - 6.8
Topic: Managing Conversation History Manually

Why use to_input_list() instead of rebuilding history from final_output strings?

A. final_output is deleted automatically after each run completes
B. Strings are not accepted as input to Runner.run
C. It is the only way to use a cheaper model
D. It preserves tool calls and results with their call IDs

Answer: D

Explanation: Plain text history would lose the tool calls and results.

### SDK - MCQ - 6.9
Topic: Managing Conversation History Manually

In a manual chat loop, what should the history become after each run?

A. Only the latest user message, so that it stays small
B. result.to_input_list()
C. An empty list, so that each turn starts afresh
D. result.final_output, stored as a single string

Answer: B

Explanation: Replacing history with the full input list carries everything forward.

### SDK - MCQ - 6.10
Topic: Managing Conversation History Manually

After a handoff, which agent should usually start the next manual-history run?

A. The original starting agent, every time
B. result.last_agent
C. A new agent created from scratch
D. Whichever agent has the most tools

Answer: B

Explanation: The agent handling the conversation should continue it.

### SDK - MCQ - 6.11
Topic: Managing Conversation History Manually

Which situation suits manual history better than a session?

A. A portal chat used by thousands of students with saved conversations
B. A support bot where users return hours later to continue
C. Any production application with more than one server
D. A test that checks a reply to a fixed, hand-built history

Answer: D

Explanation: Exact, constructed histories make tests repeatable.

### SDK - MCQ - 6.12
Topic: Managing Conversation History Manually

What is a key weakness of manual history as an app grows?

A. It doesn't work with OpenAI models, only with local models running offline
B. It can't include tool calls in the history list
C. You must store, load and separate every user's history yourself
D. It limits conversations to five turns each

Answer: C

Explanation: The bookkeeping becomes substantial with many users.

### SDK - MCQ - 6.13
Topic: Managing Conversation History Manually

With a session passed to Runner.run, what should the input contain?

A. The full history plus the new message, as with manual history
B. Only the session ID as a string
C. Only the new user input
D. Nothing; the session supplies the input

Answer: C

Explanation: The session loads earlier items itself; passing them again would duplicate them.

### SDK - MCQ - 6.14
Topic: Understanding SDK Sessions

What three steps does the SDK perform for a run with a session?

A. Encrypt, compress and upload the conversation to the cloud
B. Load stored items, run the loop, save the new items
C. Summarise, trim and translate the conversation history
D. Validate, retry and log every single model call

Answer: B

Explanation: Sessions load before the run and save after it.

### SDK - MCQ - 6.15
Topic: Understanding SDK Sessions

Which methods make up the Session interface?

A. open, read, write and close, as with ordinary Python files
B. load, run, save and delete
C. start, stop, pause and resume
D. get_items, add_items, pop_item and clear_session

Answer: D

Explanation: Any object with these four async methods can act as a session.

### SDK - MCQ - 6.16
Topic: Working with SQLiteSession

Where should a session ID come from?

A. A roll number that the user types into the chat at the very start of it
B. The user's display name as shown on their profile
C. The logged-in user's ID plus a conversation ID your app created
D. A single shared ID used for all users of the agent

Answer: C

Explanation: IDs must come from trusted data so users can't load others' conversations.

### SDK - MCQ - 6.17
Topic: Understanding SDK Sessions

What happens if every user is given the same session ID?

A. Responses become faster for everyone, because the history is shared and cached
B. The SDK automatically separates the users by name
C. Nothing; session IDs are ignored by the SDK
D. All users share one conversation and can see each other's details

Answer: D

Explanation: One ID means one shared history.

### SDK - MCQ - 6.18
Topic: Understanding SDK Sessions

Why should session retention be planned from the start?

A. Sessions stop working after a fixed number of turns unless retention is configured
B. The SDK deletes every session after one day by default
C. Stored conversations contain personal data that shouldn't be kept forever
D. Retention settings make each model call cheaper

Answer: C

Explanation: Keeping personal data indefinitely increases risk and may break rules.

### SDK - MCQ - 6.19
Topic: Working with SQLiteSession

What does SQLiteSession("demo") with no path store its data in?

A. Memory, so it is lost when the program ends
B. A file named demo.db, created in the current working folder
C. OpenAI's servers, linked to your API key
D. The user's browser storage

Answer: A

Explanation: The default database path is in-memory.

### SDK - MCQ - 6.20
Topic: Working with SQLiteSession

How do you make a SQLiteSession survive program restarts?

A. Call session.save() before the program exits, so the items are written to disk
B. Set max_turns to a large value
C. Pass a file path, e.g. SQLiteSession("id", "chats.db")
D. Use Runner.run_sync instead of Runner.run

Answer: C

Explanation: A file-backed database keeps items on disk.

### SDK - MCQ - 6.21
Topic: Understanding SDK Sessions

Can one SQLite file hold many conversations?

A. No, each conversation needs its own database file
B. Only two conversations per file are allowed
C. Yes, items are stored under each session's ID
D. Only if every conversation belongs to the same user

Answer: C

Explanation: Sessions share a database, separated by ID.

### SDK - MCQ - 6.22
Topic: Working with SQLiteSession

What does SessionSettings(limit=20) do?

A. Deletes everything except the last 20 items from storage
B. Loads only the 20 most recent items into each run
C. Limits each conversation to 20 runs in total
D. Stops the agent after 20 tool calls

Answer: B

Explanation: The full history stays stored; only recent items are loaded.

### SDK - MCQ - 6.23
Topic: Working with SQLiteSession

Which method supports an 'edit my last message' feature?

A. pop_item()
B. clear_session()
C. get_items(limit=1)
D. add_items([])

Answer: A

Explanation: pop_item removes the most recent item.

### SDK - MCQ - 6.24
Topic: Working with SQLiteSession

Why might a multi-server web app move from SQLiteSession to another session type?

A. SQLite can't store tool calls or handoff items, only plain text messages from users
B. SQLiteSession only works with local models
C. All servers need to see the same conversations in shared storage
D. SQLite sessions cost more tokens per turn

Answer: C

Explanation: A shared database or service lets every server access each conversation.

### SDK - MCQ - 6.25
Topic: Managing Conversation History Manually

What does passing previous_response_id to a run do?

A. Continues from a response stored on OpenAI's servers, so only new input is sent
B. Repeats the previous response word for word to the user, then continues the chat normally
C. Deletes the previous response from the provider's storage
D. Switches the run to a different model provider

Answer: A

Explanation: The server reconstructs earlier context from its stored responses.

### SDK - MCQ - 6.26
Topic: Conversational Agent Fundamentals

Which attribute gives the ID to pass as previous_response_id next time?

A. result.last_response_id
B. result.final_output.id
C. result.last_agent.id
D. result.session_identifier

Answer: A

Explanation: last_response_id is the ID of the run's last model response.

### SDK - MCQ - 6.27
Topic: Server-Managed Conversations

Does server-managed state reduce the input tokens you are billed for?

A. Yes, only the new message is billed as input on each turn
B. Yes, stored conversations are always free
C. No, it doubles the input tokens
D. No, the stored conversation is still processed as input

Answer: D

Explanation: It saves network traffic and code, not model input cost.

### SDK - MCQ - 6.28
Topic: Understanding SDK Sessions

Which requirement rules out server-managed conversation state?

A. Data must stay on the organisation's own servers
B. The team wants as little storage code as possible
C. The app uses an OpenAI model
D. Conversations should have a lasting ID

Answer: A

Explanation: Server-managed state stores conversations with the provider.

### SDK - MCQ - 6.29
Topic: Understanding SDK Sessions

What is OpenAIConversationsSession?

A. A local SQLite session with an OpenAI-themed name and no other differences
B. A tool that lets agents read other users' chats
C. A model setting that enables streaming
D. A session that stores items in OpenAI's Conversations API

Answer: D

Explanation: It implements the session interface on top of server-side conversations.

### SDK - MCQ - 6.30
Topic: Conversational Agent Fundamentals

Why shouldn't you combine a session with previous_response_id in the same run?

A. The SDK charges twice for the run whenever both are given
B. The model would receive duplicated history
C. Sessions only work with local models
D. previous_response_id disables tools

Answer: B

Explanation: Each run should use one way of carrying history.

### SDK - MCQ - 6.31
Topic: Understanding Agent Memory

Which is long-term memory rather than conversation history?

A. 'Which elective are you in now?', asked two messages ago in this chat
B. A correction: 'make that Friday instead'
C. The student prefers replies in Telugu, across all chats
D. The assistant's reply in the current chat

Answer: C

Explanation: Lasting facts used across conversations are long-term memory.

### SDK - MCQ - 6.32
Topic: Understanding Agent Memory

Why should 'refund RF-7720 issued' be stored as task state rather than relied on in the transcript?

A. Transcripts can't contain numbers like refund IDs, so they are removed automatically by the SDK
B. Trimmed or restarted history could lose it, and the app must act on it exactly
C. Task state is sent to the model for free
D. Refund IDs are too long for the context window

Answer: B

Explanation: Facts the application acts on need reliable, structured storage.

### SDK - MCQ - 6.33
Topic: Understanding Agent Memory

How does long-term memory reach the model?

A. The model recalls it from its training automatically, as long as the user is logged in
B. Your code or a tool retrieves it and adds it to the context
C. It is stored inside the model after each run
D. It is included in the API key

Answer: B

Explanation: Nothing from storage reaches the model unless it is put into the context.

### SDK - MCQ - 6.34
Topic: Understanding Agent Memory

Which is a poor candidate for long-term memory?

A. A student's preferred reply language
B. A learner's completed topics
C. A one-off remark that the user is tired today
D. A customer's usual delivery address, with consent

Answer: C

Explanation: Passing states aren't lasting facts.

### SDK - MCQ - 6.35
Topic: Understanding Agent Memory

Which describes short-term memory in an agent?

A. A database of facts saved over many months of earlier conversations
B. What is in the context window of the current run
C. The model's training data
D. The user's browser history

Answer: B

Explanation: Short-term memory is the current context.

### SDK - MCQ - 6.36
Topic: Building Basic Persistent Agent Memory

Why store memories under a key such as 'hostel_room'?

A. Keys make the database file smaller and much faster to search through over time
B. A new value can replace the old one instead of adding a contradiction
C. Models can only read facts that have keys
D. Keys encrypt the stored value

Answer: B

Explanation: Keyed facts update cleanly when things change.

### SDK - MCQ - 6.37
Topic: Working with SQLiteSession

Where should remember_fact get the user's identity?

A. From the run context set by the application
B. From a user_id argument that the model fills in
C. From the fact's key
D. From the last message in the session

Answer: A

Explanation: Context-based identity stops users reading or changing others' memories.

### SDK - MCQ - 6.38
Topic: Working with SQLiteSession

A sync tool uses a module-level sqlite3 connection and fails with a threading error. Why?

A. SQLite can't store text values, only numbers, so the insert fails in every tool
B. Tools aren't allowed to use databases of any kind in the Agents SDK, by design
C. The model sent the wrong arguments to the tool, so SQLite rejected the values it was given
D. Ordinary tools run in a worker thread, and the connection can't be shared across threads

Answer: D

Explanation: Open a connection inside the tool, or use an async database library.

### SDK - MCQ - 6.39
Topic: Building Basic Persistent Agent Memory

Which instruction in remember_fact's docstring improves what gets saved?

A. 'Save everything the user says, word for word, so nothing is ever lost'
B. 'Save facts about other people the user mentions'
C. 'Save the model's own conclusions about the user'
D. 'Only save facts the user stated directly; never save guesses'

Answer: D

Explanation: It steers the model toward stated, useful facts.

### SDK - MCQ - 6.40
Topic: Building Basic Persistent Agent Memory

Two common ways to bring memories back are:

A. Retraining the model regularly, or fine-tuning it on each user's stored facts
B. Loading them into dynamic instructions, or a recall tool
C. Emailing them to the user, or printing them in logs
D. Storing them in the API key, or in the model name

Answer: B

Explanation: Either inject facts into instructions or let the model fetch them on demand.

### SDK - MCQ - 6.41
Topic: Building Basic Persistent Agent Memory

Why record an updated_at timestamp on each memory?

A. So old facts can be treated with caution or expired
B. Timestamps are required by SQLite for every table that stores text
C. It makes retrieval faster
D. The model can't read facts without a date

Answer: A

Explanation: Memories go stale; timestamps let you handle that.

### SDK - MCQ - 6.42
Topic: Context Engineering for Long Conversations

Why can answer quality drop in very long conversations even within the context window?

A. Models refuse to answer when the input is over a thousand tokens long, so they guess
B. Models tend to pay less attention to details buried in long inputs
C. Long conversations switch to a cheaper model automatically
D. Tool calls stop working after twenty turns

Answer: B

Explanation: Very long inputs dilute attention and raise cost and latency.

### SDK - MCQ - 6.43
Topic: Context Engineering for Long Conversations

What is the main risk of simply trimming history to the last N items?

A. Facts mentioned before the cut-off become invisible to the model
B. It increases the cost of every turn, because trimming itself uses extra tokens
C. It deletes the stored history permanently
D. It disables the session

Answer: A

Explanation: Anything said earlier is lost from the model's view.

### SDK - MCQ - 6.44
Topic: Managing Conversation History Manually

What should summarising instructions insist on keeping?

A. Names, IDs, numbers, decisions and open questions
B. The exact wording of every greeting and thank-you in the chat
C. Only the most recent message
D. The tool definitions

Answer: A

Explanation: Summaries must preserve the details later turns depend on.

### SDK - MCQ - 6.45
Topic: Understanding SDK Sessions

What does a session_input_callback in RunConfig let you do?

A. Change the model for one agent in the run without affecting the others at all
B. Decide how stored history and new input are combined for the model
C. Encrypt the session database
D. Stream events to the user

Answer: B

Explanation: The callback returns the items the model should actually see.

### SDK - MCQ - 6.46
Topic: Understanding SDK Sessions

Which rule keeps many users' contexts separate?

A. Tools read identity from the run context, and session IDs come from trusted data
B. Create a brand new Agent object for every user, so no two users ever share one agent object
C. Ask the model which user it is talking to
D. Use one session for everyone but label messages with names

Answer: A

Explanation: Identity must come from code-controlled sources, never the chat.

### SDK - MCQ - 6.47
Topic: Context Engineering for Long Conversations

Which is good practice for retention and privacy?

A. Set a retention period and let users delete their conversations and memories
B. Keep all conversations forever, since they may be useful for improving the agent later on
C. Store personal details in traces for easier debugging
D. Let every staff member read all stored chats

Answer: A

Explanation: Limited retention and user control reduce harm and meet legal duties.

### SDK - MCQ - 6.48
Topic: Context Engineering for Long Conversations

When trimming history, why cut at whole user turns?

A. It is required by SQLite, which stores conversations one complete turn per row, and rejects anything else
B. Whole turns are cheaper to store
C. Cutting mid-exchange can leave tool results without their calls and confuse the model
D. The SDK rejects partial turns

Answer: C

Explanation: Coherent boundaries keep the remaining history understandable.

### SDK - MCQ - 6.49
Topic: Managing Conversation History Manually

A college app gives each student one continuing conversation, using the ID "user_" + their login ID. What does this choice imply?

A. Each chat the student starts is stored as a separate, new conversation
B. Students can choose which conversation to load by typing its name
C. Only the most recent message is ever stored for each student
D. It is one long conversation for the student, across all visits

Answer: D

Explanation: One ID per user means one continuing history; separate chats need separate IDs.

### SDK - MCQ - 6.50
Topic: Conversational Agent Fundamentals

An agent extracts data from each receipt independently. What happens if you add a session anyway?

A. Extraction becomes more accurate because it learns from earlier receipts
B. The session is ignored because the agent has an output_type set
C. Old receipts are resent on every run, adding cost and confusion
D. The SDK raises an error because receipts can't be stored in sessions

Answer: C

Explanation: Stateless tasks gain nothing from history and pay for it in tokens.
