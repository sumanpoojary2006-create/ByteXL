# Unit 10: Sandboxed Code Execution

Source: the revised Orbit unit quiz in the course folder, with the answer key re-spread across all four options. Option text is unchanged.

### SDK - MCQ - 10.1
Topic: Introduction to Sandboxed Agent Execution

Why is running model-written code with exec() inside your web server almost never acceptable?

A. The code runs with all of the application's permissions, files and secrets
B. exec() is far too slow for code that a language model has generated during a conversation
C. exec() can only run code that was written by a person
D. Models can't write valid Python for exec()

Answer: A

Explanation: In-process code can read credentials, change files and reach any network service.

### SDK - MCQ - 10.2
Topic: Introduction to Sandboxed Agent Execution

Who can influence the code an agent runs?

A. Only the model provider, because it trained the model that writes all of the code
B. Anyone whose content reaches the model's context, including users and documents
C. Only the developer who wrote the instructions
D. Nobody; model code is always predictable

Answer: B

Explanation: Users, uploaded files and web pages all shape what the model writes.

### SDK - MCQ - 10.3
Topic: Introduction to Sandboxed Agent Execution

Which is NOT one of the four things a sandbox boundary should control?

A. The model's temperature
B. Which files the code can see inside the sandbox and on the host machine
C. Network access
D. Secrets

Answer: A

Explanation: Files, network, resources and secrets are the boundary's concerns.

### SDK - MCQ - 10.4
Topic: Introduction to Sandboxed Agent Execution

A public agent analyses files uploaded by anyone. What isolation is appropriate?

A. A local workspace on the web server, because it is the fastest option available to most teams
B. In-process exec() with a try/except
C. A strongly isolated sandbox, such as a hosted sandbox or microVM
D. No isolation, if the model is large enough

Answer: C

Explanation: Untrusted inputs call for strong isolation.

### SDK - MCQ - 10.5
Topic: Introduction to Sandboxed Agent Execution

What is a key risk of print(os.environ) in sandboxed code?

A. It slows the sandbox down so much that every later command in the session times out
B. It deletes environment variables
C. It disables the network
D. Secrets in environment variables can be exposed to the model and user

Answer: D

Explanation: Anything printed becomes output the model reads and may repeat.

### SDK - MCQ - 10.6
Topic: Introduction to Sandboxed Agent Execution

What makes isolated execution easy to recover from after a bad run?

A. The model automatically rewrites any harmful code before the sandbox runs it
B. It keeps a backup of the host's files
C. The sandbox can simply be discarded
D. It refuses to run any command that fails

Answer: C

Explanation: Damage stays inside a disposable environment.

### SDK - MCQ - 10.7
Topic: Introduction to Sandboxed Agent Execution

A README in a downloaded repository tells the agent to run a setup script. What is this a risk of?

A. A normal part of every software project that agents should always follow without question
B. A network timeout
C. Prompt injection leading to harmful code execution
D. A resource limit

Answer: C

Explanation: Content the agent reads can steer what it runs.

### SDK - MCQ - 10.8
Topic: Introduction to Sandboxed Agent Execution

Which code can reasonably run in-process?

A. A fixed function you wrote and reviewed, such as a GST calculation
B. Python written by the model in response to a user's request during a chat session
C. Code from an uploaded file
D. Commands suggested by a web page

Answer: A

Explanation: Ordinary reviewed application code is not model-generated.

### SDK - MCQ - 10.9
Topic: Sandboxes and Execution Environments

What does the 'trust model' decide in sandbox design?

A. Which model provider to trust with the conversation and its tool calls
B. How strong the isolation must be, based on who can influence the code
C. How much the sandbox costs
D. Which programming language to use

Answer: B

Explanation: More untrusted influence means stronger isolation.

### SDK - MCQ - 10.10
Topic: Introduction to Sandboxed Agent Execution

Which outcome is a 'resource exhaustion' risk?

A. Code that sends the student database to an external server over the network
B. An infinite loop that freezes the machine
C. Printing an API key
D. Deleting the output folder

Answer: B

Explanation: Runaway loops and memory use exhaust resources.

### SDK - MCQ - 10.11
Topic: Native Sandbox Agents in the OpenAI SDK

What is a SandboxAgent?

A. A separate framework that replaces the Runner with its own execution loop entirely
B. A hosted tool for running Python snippets
C. A guardrail for code
D. An Agent subclass with a workspace manifest and sandbox capabilities

Answer: D

Explanation: It keeps the normal Agent and Runner flow and adds a workspace.

### SDK - MCQ - 10.12
Topic: Native Sandbox Agents in the OpenAI SDK

Where is the sandbox client chosen?

A. On the SandboxAgent itself, as one of its required fields when it is created
B. In the manifest
C. In the model settings
D. At run time, in RunConfig(sandbox=SandboxRunConfig(client=...))

Answer: D

Explanation: The same agent can run on different clients in different environments.

### SDK - MCQ - 10.13
Topic: Native Sandbox Agents in the OpenAI SDK

What does Capabilities.default() include?

A. Shell, Filesystem, Skills, Memory and Compaction, so that every feature is enabled
B. Filesystem, Shell and Compaction
C. Only Shell
D. No tools at all

Answer: B

Explanation: Skills and Memory must be added explicitly.

### SDK - MCQ - 10.14
Topic: Native Sandbox Agents in the OpenAI SDK

Which tool does the Shell capability give the model?

A. exec_command
B. apply_patch, which edits files in the workspace by describing changes to them
C. view_image
D. web_search

Answer: A

Explanation: exec_command runs commands in the workspace.

### SDK - MCQ - 10.15
Topic: Native Sandbox Agents in the OpenAI SDK

What does a manifest describe?

A. The starting contents of the workspace
B. The model's instructions, tools and output type, which the sandbox uses to plan its work
C. The sandbox's billing plan
D. The user's permissions in your app

Answer: A

Explanation: Anything not in the manifest isn't in the workspace.

### SDK - MCQ - 10.16
Topic: Native Sandbox Agents in the OpenAI SDK

Which manifest entry copies a directory from the machine running the agent?

A. Dir(), which creates an empty directory in the workspace for the agent's outputs
B. LocalDir(src=...)
C. File(content=...)
D. GitRepo(...)

Answer: B

Explanation: LocalDir copies host files into the workspace.

### SDK - MCQ - 10.17
Topic: Native Sandbox Agents in the OpenAI SDK

What does the SDK documentation say about UnixLocalSandboxClient on Linux?

A. It provides the same strong isolation as a virtual machine, with no extra configuration
B. It adds no OS-level confinement; use it only for trusted work
C. It blocks all network access
D. It encrypts every file

Answer: B

Explanation: Use Docker or a hosted sandbox for untrusted commands.

### SDK - MCQ - 10.18
Topic: Restricting Sandbox Capabilities

How can you let an agent edit files but not run arbitrary commands?

A. Write 'never run commands' in the agent's instructions and trust the model to follow it
B. Use UnixLocalSandboxClient
C. capabilities=[Filesystem()]
D. Remove the manifest

Answer: C

Explanation: Without Shell, there is no exec_command tool.

### SDK - MCQ - 10.19
Topic: Native Sandbox Agents in the OpenAI SDK

Where does safety mainly come from with a sandbox agent?

A. The design of each specific function tool, as with a standard agent's tools
B. The sandbox's boundary and limits
C. The length of the instructions
D. The model's size

Answer: B

Explanation: General shell and file tools make the environment the main safeguard.

### SDK - MCQ - 10.20
Topic: Native Sandbox Agents in the OpenAI SDK

Which task does NOT need a SandboxAgent?

A. Fixing a failing test in a Python project and rerunning the whole test suite afterwards
B. Analysing a large spreadsheet with code
C. Converting 200 documents into one report
D. Answering fee questions with a get_fee_balance tool

Answer: D

Explanation: No files or code execution are involved.

### SDK - MCQ - 10.21
Topic: Sandboxes and Execution Environments

When is a hosted code interpreter the simplest choice?

A. When an agent maintains a large codebase across many separate runs over several weeks
B. For occasional calculations or analysis during a conversation
C. When code must run on your own servers
D. For any untrusted public workload

Answer: B

Explanation: Quick, conversational analysis suits a hosted interpreter.

### SDK - MCQ - 10.22
Topic: Sandboxes and Execution Environments

What is the main isolation weakness of containers?

A. Containers can't be given any network settings, so they always have full internet access
B. They take minutes to start
C. They share the host's operating system kernel
D. They can't run Python

Answer: C

Explanation: A kernel vulnerability or misconfiguration can allow escape.

### SDK - MCQ - 10.23
Topic: Sandboxes and Execution Environments

Why are microVMs attractive for agent sandboxes?

A. They are free to run at any scale, with no usage costs from providers
B. They don't need an operating system
C. They give unlimited CPU
D. Strong VM-style isolation with fast start-up

Answer: D

Explanation: They combine VM isolation with near-container speed.

### SDK - MCQ - 10.24
Topic: Sandboxes and Execution Environments

Which is a typical benefit of hosted sandbox providers?

A. Your workspace data never leaves your own servers at any point during the run
B. They work without any internet connection
C. Managed strong isolation without running the infrastructure yourself
D. They need no configuration at all

Answer: C

Explanation: Providers handle isolation, updates and scaling.

### SDK - MCQ - 10.25
Topic: Sandboxes and Execution Environments

Which provider is known for configurable CPU, memory and GPUs for heavier workloads?

A. UnixLocal, which runs commands directly on your own machine without any limits
B. A hosted code interpreter
C. Modal
D. Docker without options

Answer: C

Explanation: Modal sandboxes accept CPU and memory requests and limits.

### SDK - MCQ - 10.26
Topic: Native Sandbox Agents in the OpenAI SDK

What is a persistent sandbox workspace's key advantage over a hosted code interpreter?

A. Files and state can be kept and resumed across runs
B. It is always cheaper to run, whatever the size or length of the task
C. It needs no setup
D. It only works with OpenAI models

Answer: A

Explanation: Long multi-step work on files benefits from persistence.

### SDK - MCQ - 10.27
Topic: Native Sandbox Agents in the OpenAI SDK

A developer's prototype on their laptop needs no network. Which environment is sensible?

A. A public hosted sandbox with full internet access and every capability enabled
B. In-process exec()
C. No sandbox at all
D. A Docker container with network_mode set to none

Answer: D

Explanation: Local, cheap and isolated enough for trusted development.

### SDK - MCQ - 10.28
Topic: Sandboxes and Execution Environments

What is a cost of hosted sandboxes?

A. They provide weaker isolation than running code directly on your own laptop
B. They can't run Python
C. They have no start-up time
D. Usage fees and data living on a provider's infrastructure

Answer: D

Explanation: Isolation and convenience come with fees and an external dependency.

### SDK - MCQ - 10.29
Topic: Native Sandbox Agents in the OpenAI SDK

Why is it useful that the SDK chooses the sandbox client at run time?

A. The same agent can use a light option in development and strong isolation in production
B. It lets the model itself decide which sandbox to use for each individual command that it runs
C. It removes the need for a manifest
D. It makes all clients equally secure

Answer: A

Explanation: Environment choice is separated from agent definition.

### SDK - MCQ - 10.30
Topic: Sandboxes and Execution Environments

Which scenario most needs a hosted sandbox rather than a container on your own server?

A. Running your team's own unit tests on code that your team has written and reviewed
B. Formatting a date
C. Reading a config file you wrote
D. Running code from repositories submitted by strangers

Answer: D

Explanation: Unknown code calls for the strongest practical isolation.

### SDK - MCQ - 10.31
Topic: Executing Code and Managing Workspaces

What does an exit code of 0 mean?

A. The command printed nothing at all to its output, even if it ran completely
B. The command timed out
C. The sandbox crashed
D. The command succeeded

Answer: D

Explanation: 0 means success; anything else means failure.

### SDK - MCQ - 10.32
Topic: Executing Code and Managing Workspaces

A command prints 'Everything looks good!' but exits with code 2. What should the agent conclude?

A. It succeeded, because the printed message is the most reliable signal of success
B. It failed
C. It is still running
D. The sandbox is broken

Answer: B

Explanation: Trust the exit code over reassuring text.

### SDK - MCQ - 10.33
Topic: Executing Code and Managing Workspaces

Where do error messages such as tracebacks normally go?

A. stderr
B. stdout, mixed in with the command's normal printed results and data
C. The exit code
D. The manifest

Answer: A

Explanation: stderr carries errors and warnings.

### SDK - MCQ - 10.34
Topic: Native Sandbox Agents in the OpenAI SDK

How does the SDK's shell tool present output to the model?

A. Only the exit code, with all printed output discarded to save tokens
B. The exit code plus the combined output
C. Only stderr
D. Only stdout

Answer: B

Explanation: The model reads both the code and what was printed.

### SDK - MCQ - 10.35
Topic: Introduction to Sandboxed Agent Execution

Why limit how much command output is returned to the model?

A. Long outputs make the command itself run noticeably more slowly inside the sandbox
B. The model can't read numbers
C. Large logs would fill the context; write them to files and print summaries
D. Output is billed per character by the sandbox

Answer: C

Explanation: Truncation keeps context manageable.

### SDK - MCQ - 10.36
Topic: Executing Code and Managing Workspaces

What are execution artifacts?

A. Useful products of a run, such as reports, charts or patched files
B. The tool definitions that the Shell and Filesystem capabilities give to the model
C. Error messages
D. The model's reasoning

Answer: A

Explanation: Artifacts must be collected before the workspace is discarded.

### SDK - MCQ - 10.37
Topic: Executing Code and Managing Workspaces

Why treat artifacts as untrusted output?

A. Artifacts are always encrypted and need to be decrypted before anyone can read them
B. Code that produced them may have been wrong or manipulated
C. They are too small to matter
D. The SDK deletes them automatically

Answer: B

Explanation: Check types and sizes before passing them on.

### SDK - MCQ - 10.38
Topic: Native Sandbox Agents in the OpenAI SDK

What does the view_image tool let the model do?

A. Generate brand-new images from text prompts, such as posters and illustrations
B. Look at an image in the workspace, such as a chart it made
C. Upload images to the web
D. Resize images

Answer: B

Explanation: It can check that a generated chart looks right.

### SDK - MCQ - 10.39
Topic: Executing Code and Managing Workspaces

What is the difference between session state and a snapshot?

A. Session state reconnects to the same backend; a snapshot restores saved files into a new session
B. They are exactly the same thing, stored under two different names in the SDK for the sake of convenience
C. Snapshots store the conversation only
D. Session state deletes the workspace

Answer: A

Explanation: Two ways to resume: reconnect, or restore files.

### SDK - MCQ - 10.40
Topic: Executing Code and Managing Workspaces

Why clean up sandbox sessions you no longer need?

A. Unused sessions automatically delete the agent's code and instructions
B. Cleanup makes the model smarter
C. Sessions can't be reused anyway
D. Idle sandboxes cost money and hold data

Answer: D

Explanation: Discard what you don't need, and decide retention for snapshots.

### SDK - MCQ - 10.41
Topic: Introduction to Sandboxed Agent Execution

What is the 'blast radius' of a failure?

A. The number of users who report the failure to the support team within an hour
B. How much damage the failure can do
C. The size of the sandbox image
D. The time a command takes

Answer: B

Explanation: Sandbox design aims to keep it small.

### SDK - MCQ - 10.42
Topic: Native Sandbox Agents in the OpenAI SDK

What is the right default for network access in most sandboxes?

A. Full access, so the agent can install whatever packages it needs during the run
B. Access to every domain except social media
C. No network
D. Network only for the model

Answer: C

Explanation: Grant network only when the task needs it, as narrowly as possible.

### SDK - MCQ - 10.43
Topic: Restricting Sandbox Capabilities

How can an agent use packages without network access at run time?

A. Build them into the sandbox image or template in advance
B. It can't; every agent needs full internet access in order to use any Python package
C. Ask the user to email them
D. Use exec() on the host

Answer: A

Explanation: Pre-installation removes the need for runtime downloads.

### SDK - MCQ - 10.44
Topic: Restricting Sandbox Capabilities

What does UnixLocalSandboxClient(inherit_host_environment=False) do?

A. Gives the workspace full OS-level isolation from the host, like a virtual machine
B. Disables the shell
C. Blocks the network
D. Stops the host's environment variables, such as API keys, being passed in

Answer: D

Explanation: It filters environment variables, though it adds no confinement.

### SDK - MCQ - 10.45
Topic: Restricting Sandbox Capabilities

How should an agent get specific data from your database into a sandbox?

A. Give the sandbox the database password so the agent's own code can query whatever it needs
B. Ask the model to remember the data
C. Have a function tool outside the sandbox fetch the data and place it in the workspace
D. Copy the whole database into the manifest

Answer: C

Explanation: Privileged work stays outside; the sandbox gets only the data needed.

### SDK - MCQ - 10.46
Topic: Restricting Sandbox Capabilities

Why run the agent's tools as a specific user with run_as?

A. So permissions can make inputs read-only and only outputs writable
B. So the model can log in to external websites using that user's own saved passwords
C. It makes commands faster
D. It's required for every SandboxAgent

Answer: A

Explanation: File permissions then limit what a confused agent can change.

### SDK - MCQ - 10.47
Topic: Restricting Sandbox Capabilities

Which is a sensible per-sandbox time control?

A. No limit at all, so that long jobs are never interrupted for any reason
B. Restarting the sandbox every second
C. A maximum lifetime so forgotten sandboxes shut down
D. Letting the model decide when to stop

Answer: C

Explanation: Lifetimes stop runaway jobs and forgotten sessions.

### SDK - MCQ - 10.48
Topic: Restricting Sandbox Capabilities

Why copy only the uploaded files into the workspace rather than the whole project?

A. Copying whole projects is not supported by LocalDir entries in a manifest
B. Projects are too large for any sandbox
C. The model can't read project files
D. The whole project may include source code, config and .env secrets

Answer: D

Explanation: Only what the task needs should be inside the boundary.

### SDK - MCQ - 10.49
Topic: Restricting Sandbox Capabilities

Repeated hits on a sandbox's memory limit most likely mean what?

A. The task needs more, or the agent is doing something wasteful; investigate
B. The sandbox is broken beyond repair and should never be used for this task again
C. The network is disabled
D. The model is too small

Answer: A

Explanation: Limits are signals to investigate, not just walls.

### SDK - MCQ - 10.50
Topic: Restricting Sandbox Capabilities

Which change removes an entire class of risk for a report-writing sandbox agent?

A. Adding a longer and more detailed set of instructions about which commands are safe to run
B. Using a larger model
C. Removing the Shell capability if it doesn't need to run code
D. Turning on tracing

Answer: C

Explanation: Without a shell, arbitrary command execution is impossible.
