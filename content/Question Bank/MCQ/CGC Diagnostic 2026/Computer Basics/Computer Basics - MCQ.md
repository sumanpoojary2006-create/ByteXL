# Computer Basics - MCQ

CGC proctored diagnostic, 10/09/2026, CSE + CSE Apex + ECE. Section: Computer Basics, 15 questions, 1 mark each.
Subject `tactical`, topic `computer-basics`, no tags. The uploaded rows carry subtopic `sample-subtopic`, because the platform has no slugs for the real subtopics named in these headings.
All fifteen are new. No code appears in this section, and no question assumes programming, web or database exposure. Explanations below are the authoring record; the uploaded rows carry none.

## Question 1 (easy / understand / computer-basics / memory-and-storage)

A student has been typing an assignment for two hours without saving it once. The building loses power, and when the machine comes back on the document is gone, although every file she saved last week is still there. Why was only the unsaved work lost?

1. The processor discards open documents whenever it stops running
2. Unsaved work sits in RAM, which needs power to hold its contents **(correct)**
3. The hard disk erases any file that was open when the power failed
4. Word processors delete their own temporary files on shutdown

**Answer:** 2

**Explanation:** Everything a program is currently working on is held in RAM, and RAM keeps its contents only while it is powered; saving is the act of copying that work to storage, which does not need power to remember. The hard-disk answer is the tempting one, because the machine really did shut down without closing anything, but the week-old files survived the same abrupt cut, which is exactly the evidence that storage is not what lost the work. The processor holds no documents at all, and a temporary file, had one existed, would have been the thing that survived rather than the thing that vanished.

## Question 2 (medium / apply / computer-basics / memory-and-storage)

A college lab machine is sluggish in two different ways: opening one very large video file takes a long time, and the machine crawls once about fifteen browser tabs and a photo editor are open together. The technician has budget to add more RAM and nothing else. Which of the two complaints should he expect that to fix?

1. The time taken to read the large video file off the disk
2. The speed at which the processor performs each calculation
3. The time the monitor takes to redraw the screen after a change
4. The slowdown when many programs are open at the same time **(correct)**

**Answer:** 4

**Explanation:** RAM is where open programs live, so adding it directly raises how many can be resident at once before the machine starts struggling for room. Reading a large file is the tempting answer, because it is the complaint that sounds most like a memory problem, but the file has to travel off the disk at the disk's speed no matter how much RAM is waiting to receive it. The processor's speed per calculation and the monitor's refresh are set by different components entirely and are unaffected by the upgrade.

## Question 3 (hard / analyze / computer-basics / memory-and-storage)

A machine with 4 GB of RAM and 400 GB of free disk space becomes very slow whenever a dozen applications are open. While it is slow, the disk activity light stays on almost continuously, even though nobody is opening or saving any file. What best explains what the system is doing?

1. The disk is being reorganised in the background by the system
2. The free disk space is being converted into extra RAM permanently
3. It is shuttling data between RAM and the disk to make room in RAM **(correct)**
4. The processor reads each program straight off the disk by design

**Answer:** 3

**Explanation:** When the open programs need more room than RAM has, the system parks the least-needed parts on disk and fetches them back when they are touched again. That traffic is the constant disk light, and because disk is far slower than RAM it is also the slowdown. Background reorganisation is the tempting answer, since it too would light the disk, but it would not be triggered by the number of open applications and would not ease the moment some are closed. Disk space is never turned into RAM, and a processor cannot execute anything until it has been brought into memory.

## Question 4 (medium / understand / computer-basics / operating-system-role)

On a laptop with a single processor, a student plays music, downloads a file and types in a document, and all three appear to continue without interruption. Which is responsible for letting all three make progress?

1. The operating system, which shares processor time among the three **(correct)**
2. The processor, which is built to run three programs at one instant
3. The applications, which agree among themselves how to take turns
4. The RAM, which reserves a separate area for each running program

**Answer:** 1

**Explanation:** A single processor runs one instruction stream at a time; the operating system switches between the programs fast enough that a human perceives all of them as continuous. The processor answer is the tempting one, because the behaviour genuinely looks simultaneous, but that appearance is produced by the switching rather than by the hardware doing three things at one instant. Applications are written independently and cannot negotiate with each other, and RAM does hold a separate area per program but storage of that kind decides nothing about who runs next.

## Question 5 (medium / apply / computer-basics / files-and-formats)

A student is sent a file called notes.pdf. He renames it to notes.docx so that it will open in his word processor. The word processor now reports that the file is damaged or in an unsupported format. What actually happened?

1. Renaming converted the file, but the conversion was interrupted
2. The file was locked by the system after the rename operation
3. A PDF can only ever be opened by the program that produced it
4. The name on the file changed but the bytes inside it did not **(correct)**

**Answer:** 4

**Explanation:** An extension is a label that tells the system which program to hand a file to; it describes the contents but does not determine them. The word processor obeyed the new label, opened the file, found PDF structure where it expected its own, and reported the mismatch. The interrupted-conversion answer is the tempting one, because the error message sounds like damage, but nothing converted anything: renaming rewrites only the name. Changing an extension does not lock a file, and PDFs are widely readable by programs other than the one that wrote them.

## Question 6 (easy / understand / computer-basics / system-and-application-software)

A new laptop arrives carrying Windows, a web browser and a photo editor. Which of the three has to be present and running before either of the other two can do anything at all, and why?

1. The browser, because the photo editor fetches its updates through it
2. The photo editor, because it registers the display settings
3. Windows, because applications reach the hardware only through it **(correct)**
4. None of them; each of the three can run on its own

**Answer:** 3

**Explanation:** An application never speaks to the disk, the screen or the network directly. It asks the operating system, which owns those resources and arbitrates between everything that wants them, so without the operating system there is nothing for an application to run on. The independent answer is the tempting one, because the browser and the editor plainly do not need each other, and that much is true, but needing no other application is not the same as needing no operating system. The other two options invent dependencies that do not exist in either direction.

## Question 7 (easy / apply / computer-basics / units-of-data)

A student wants to carry a recorded lecture of about 4,000 MB on an 8 GB pen drive that is currently empty. Will it fit, and on what reasoning?

1. No, because 4,000 MB is a larger quantity than 8 GB
2. Yes, because 4,000 MB is roughly 4 GB, which is under 8 GB **(correct)**
3. No, because a pen drive holds documents rather than video
4. Yes, because drive capacity and file size are measured differently

**Answer:** 2

**Explanation:** A gigabyte is about a thousand megabytes, so 4,000 MB is about 4 GB and occupies roughly half the drive. The first answer is the tempting one for anyone who compares the numbers 4,000 and 8 without converting the units, which is exactly the mistake the question is looking for. A pen drive stores any kind of file, and capacity and file size are quoted in the same units, which is what makes the comparison possible in the first place.

## Question 8 (medium / apply / computer-basics / binary-representation)

The front panel of a machine has four indicator lights in a row. Each light is independently either on or off, and the technician wants to give a different meaning to every possible pattern. How many distinct patterns are available?

1. 16 patterns, because each light doubles the number of patterns **(correct)**
2. 8 patterns, because the four lights are read as two pairs
3. 4 patterns, one for each light that could be switched on
4. 24 patterns, because four lights can be ordered in 24 different ways

**Answer:** 1

**Explanation:** Each light contributes an independent two-way choice, so the count doubles per light: 2 x 2 x 2 x 2, or 16. This is the same reasoning that gives four bits sixteen values. The 4-pattern answer is the tempting one, because it counts the lights rather than the combinations of them, and it quietly assumes only one light is ever lit. The 24 answer counts rearrangements of four distinct items, which is a different question, and the pairing in the 8-pattern answer has no basis in how the panel works.

## Question 9 (medium / understand / computer-basics / data-representation)

A ten-page typed report takes up a few tens of kilobytes. A ten-second clip recorded on the same phone takes up several megabytes, hundreds of times more, even though it lasts far less time than it takes to read the report. What is the reason?

1. Video is written to a less efficient region of the storage device
2. Text is compressed automatically whereas video cannot be compressed
3. A video stores many complete images every second, plus the sound **(correct)**
4. Video is quoted in megabytes while text is quoted in kilobytes

**Answer:** 3

**Explanation:** Size follows from how much has to be recorded. A page of text is a few thousand characters, while a second of video is dozens of full images plus an audio track, and ten seconds of that dwarfs ten pages of characters. The unit answer is the tempting one because the observation inside it is correct, but it mistakes the consequence for the cause: the units differ because the sizes differ, not the other way round. Storage regions do not vary in efficiency by file type, and video is in fact heavily compressed, which is why the gap is only hundreds of times rather than more.

## Question 10 (easy / understand / computer-basics / how-the-web-works)

A student types his college's web address into a browser and the home page appears a moment later. Which of these had to happen before the browser could contact the college's server at all?

1. The typed name had to be turned into a numeric address first **(correct)**
2. The browser had to copy the whole site onto the hard disk first
3. The name had to be looked up in a search engine's index
4. The college's server had to be warned in advance of the visit

**Answer:** 1

**Explanation:** Machines on a network find each other by numeric address, so a typed name is first resolved into one, and only then can a request be sent. The search-engine answer is the tempting one, because students reach most sites by searching, but a search engine is a convenience for finding an address rather than a step in reaching one that is already known. A browser downloads only the page it is asked for, and no server is told in advance who is about to visit.

## Question 11 (medium / analyze / computer-basics / network-performance)

On a hostel network, a large software download finishes quickly at a high and steady rate, but video calls on the same connection break up, with the other person's voice arriving in bursts. What does this pattern suggest about the connection?

1. It is too slow overall to carry a video call of any quality
2. A video call moves more total data per minute than the download did
3. Downloads use the network while calls are limited by the processor
4. It carries plenty of data, but with delay that varies unpredictably **(correct)**

**Answer:** 4

**Explanation:** The two activities are sensitive to different properties. A download only needs volume over time and can absorb an uneven delay by buffering, whereas a call needs each small piece to arrive on schedule, so unpredictable delay is heard directly as breaking up. The too-slow answer is the tempting one, because everyone reads a bad call as a slow connection, but the fast download is evidence against it. A call is far lighter in total data than a large download, and both are network activities.

## Question 12 (medium / understand / computer-basics / local-networks-and-the-internet)

The internet link to a college lab fails, and no machine in the lab can open any external website. Students in that lab can still open and edit documents on the lab's own file server. What does this show?

1. The file server holds a stored copy of the sites being requested
2. The lab machines are joined to one another on a local network **(correct)**
3. Local and external access share one path, so this cannot happen
4. The file server has switched over to a mobile data connection

**Answer:** 2

**Explanation:** The lab machines and the file server are connected to one another on the local network, and traffic between them never leaves the building, so the failure of the link to the outside world does not touch it. The cached-copy answer is the tempting one, because caching is a real technique for surviving outages, but it would explain external pages still opening, not internal documents still being editable. The impossibility answer contradicts what was observed, and a file server does not carry its own mobile link.

## Question 13 (medium / apply / computer-basics / source-code-and-execution)

A student writes a program in a lab, and emails the source file to a friend whose laptop has no programming tools installed. The file arrives intact and opens perfectly in a text editor, but there is no way to make the program actually run. Why?

1. The file holds instructions as text that must first be translated **(correct)**
2. A program can only ever run on the exact machine where it was written
3. The file was corrupted, because source files cannot be emailed
4. The friend needs a processor of the same brand to open the file

**Answer:** 1

**Explanation:** Source code is written for people to read, and something has to turn it into the instructions a processor executes before it can run; that translator is exactly what the friend's laptop lacks. The same-machine answer is the tempting one, because a program that works in the lab and not elsewhere does look machine-bound, but the file opening perfectly in a text editor rules out both corruption and any transfer problem, and points at what is missing on the receiving machine rather than at the file.

## Question 14 (easy / remember / computer-basics / input-and-output-devices)

A self-service kiosk in a canteen shows the day's menu on a touchscreen, and a customer chooses items by tapping them. How is the touchscreen best classified?

1. As an input device only, since it receives the customer's taps
2. As an output device only, since it displays the menu
3. As both an input device and an output device in one unit **(correct)**
4. As a storage device, since it holds the menu being shown

**Answer:** 3

**Explanation:** The screen shows the menu, which is output, and registers the taps, which is input; a single unit doing both is why touchscreens replaced the screen-and-keypad pair. The input-only answer is the tempting one, because the tapping is the part the question draws attention to, but the customer has to see the menu before tapping, and that is the same piece of glass. The menu itself is held in the kiosk's memory, not in the screen.

## Question 15 (hard / analyze / computer-basics / cloud-and-remote-storage)

A student edits a document in a web-based editor on her phone while travelling, closes it, and hours later opens the same document in a browser on a lab computer she has never used before. The edits are there. Her phone has been switched off since the journey. Where is the authoritative copy of the document?

1. On the phone, which sent a copy across when the lab PC opened it
2. On a server that both of the devices reach over the network **(correct)**
3. On both devices, which compare their copies whenever either opens
4. In the browser's memory, which is shared between signed-in devices

**Answer:** 2

**Explanation:** The phone being switched off is the decisive detail: a copy cannot have come from it, so the document must already have been held somewhere both devices can reach independently, which is what a web-based editor does. The phone answer is the tempting one, because file transfer between one's own devices is a familiar picture, but it requires the phone to be reachable. Comparing copies has the same defect, and a browser's memory belongs to one machine and is discarded when the page closes.
