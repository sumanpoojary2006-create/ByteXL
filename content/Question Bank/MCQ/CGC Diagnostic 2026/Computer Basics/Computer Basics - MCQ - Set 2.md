# Computer Basics - MCQ - Set 2

CGC proctored diagnostic, 10/09/2026, CSE + CSE Apex + ECE. Section: Computer Basics, 15 questions, 1 mark each. Set 2 is a parallel form of Set 1, matching its difficulty split and its coverage of five areas, and sharing no concept with it.
Subject `tactical`, topic `computer-basics`, no tags. The uploaded rows carry subtopic `sample-subtopic`, because the platform has no slugs for the real subtopics named in these headings.
Explanations below are the authoring record; the uploaded rows carry none.

## Question 1 (easy / understand / computer-basics / memory-and-storage)

A shop's spec sheet for a laptop lists two numbers: 8 GB and 512 GB. A customer asks which of the two tells her how many films, photographs and documents she will be able to keep on the machine. Which number answers her question, and why?

1. 8 GB, because the larger figure describes the screen resolution
2. 8 GB, because files are always kept in the faster of the two
3. 512 GB, because that is the storage the files are kept on **(correct)**
4. Neither, because file capacity is a separate figure not listed

**Answer:** 3

**Explanation:** The two numbers describe different components: the smaller is memory, which holds only what is open right now and is emptied when the machine is switched off, and the larger is storage, which is where saved files live between sessions. The faster-of-the-two answer is the tempting one, because memory genuinely is the faster of the pair, but speed is not what decides where a saved film sits. Screen resolution is quoted separately and never in gigabytes.

## Question 2 (medium / apply / computer-basics / files-and-storage)

A student copies a folder of photographs from his laptop onto a pen drive, then hands the pen drive to a friend and goes home. That evening he wants the photographs again. What is the situation on his laptop?

1. They are still there, because copying leaves the original behind **(correct)**
2. They are gone, because copying to a drive transfers the folder
3. They are still there, but only until the laptop is next restarted
4. They are gone, but the laptop can rebuild them from the pen drive

**Answer:** 1

**Explanation:** Copying produces a second, independent version and leaves the first untouched; that is exactly what distinguishes it from moving, which removes the original once the destination has it. The transfer answer is the tempting one, because handing over a pen drive feels like handing over the photographs themselves, but what was handed over is a duplicate. Nothing about a restart affects saved files, and a laptop does not reach across to a drive that is no longer plugged into it.

## Question 3 (hard / analyze / computer-basics / storage-performance)

A lab swaps a machine's mechanical hard disk for a solid-state drive and changes nothing else. The machine now starts up in twenty seconds rather than two minutes, and applications open almost instantly. A game that was running poorly, however, runs exactly as poorly as before once it has loaded. Why?

1. The game keeps its own files on the old disk, which is still fitted
2. Solid-state drives are quicker to read from but much slower to write
3. The game has to be reinstalled before it can use the faster drive
4. Once loaded, the game's speed depends on the processor and graphics **(correct)**

**Answer:** 4

**Explanation:** A faster drive shortens every step that consists of moving data off storage, which is what starting up and opening an application mostly are. Running a game frame by frame is computation rather than loading, so it is bounded by the processor and graphics hardware, neither of which was touched. The reinstall answer is the tempting one, because it sounds like the sort of thing that makes new hardware take effect, but the evidence rules it out: the game already loads from the new drive, since load times improved.

## Question 4 (medium / understand / computer-basics / operating-system-role)

A drawing application stops responding to clicks and its window goes blank, while the rest of the machine carries on normally. The student opens the system's task list and ends that one application, and everything else is unaffected. What does this show about how the machine is organised?

1. That a blank window is the only symptom the system can detect
2. That the operating system keeps applications apart and can stop one **(correct)**
3. That applications monitor each other and shut down the failing one
4. That ending an application always recovers the work it had open

**Answer:** 2

**Explanation:** The operating system keeps each running application in its own compartment, which is why one can fail without taking the others down, and it retains the authority to end any of them on request. The peer-monitoring answer is the tempting one, because ending the application from a list makes it look as though something was watching it, but the watcher is the operating system rather than the other applications. Ending an application discards whatever it had not saved, which is the cost of doing it.

## Question 5 (easy / understand / computer-basics / files-and-folders)

A student keeps a file called notes.txt inside a folder named Physics and another file, also called notes.txt, inside a folder named Chemistry. Both sit on the same drive, and the system accepts this without complaint. Why is there no conflict?

1. A file is identified by its folder as well as by its own name **(correct)**
2. The system silently renamed the second file when it was saved
3. Two files may share a name as long as their contents differ
4. Text files are exempt from the rule against duplicate names

**Answer:** 1

**Explanation:** What identifies a file is the whole path to it, folder and name together, so the two files have different identities even though the last part of each is the same. The differing-contents answer is the tempting one, because it correctly senses that something must distinguish the two, but the system never inspects contents to decide this. Nothing was renamed, and the rule that does exist -- no two files with the same name in the same folder -- applies to text files like any other.

## Question 6 (medium / understand / computer-basics / device-drivers)

A department buys a printer of a model nobody has used before. It is plugged in and powered on correctly, but nothing prints until a piece of software supplied by the printer's manufacturer is installed on the computer. What is that software for?

1. It converts documents into the paper sizes the printer supports
2. It unlocks the printer, which ships disabled until it is registered
3. It tells the operating system how to communicate with this model **(correct)**
4. It reserves part of the computer's memory for the printer's use

**Answer:** 3

**Explanation:** Every model of hardware expects instructions in its own particular form, and the operating system cannot know each one in advance, so the manufacturer supplies the piece that translates between them. The unlocking answer is the tempting one, because installing something before a device works does feel like unlocking it, but the printer is not disabled: the computer simply has no way to address it yet. Paper sizes and memory are handled once that channel exists, not instead of it.

## Question 7 (medium / apply / computer-basics / data-representation)

Two photographs are taken of the same wall with the same camera and saved in the same format. One is saved at full resolution and the other at half the width and half the height. Roughly how do their file sizes compare?

1. The smaller one is about half the size, since one dimension halved
2. The smaller one is about a quarter the size, since both halved **(correct)**
3. They are about the same size, since the subject is identical
4. The smaller one is about an eighth, since colour also reduces

**Answer:** 2

**Explanation:** An image is a grid of dots, so halving the width and the height quarters the number of dots and therefore roughly quarters the data to be stored. The half-size answer is the tempting one, because 'half resolution' is stated once and reads as a single halving, but it names both dimensions. The subject in front of the lens does not set the size, and nothing in the question reduces the colour recorded per dot.

## Question 8 (medium / understand / computer-basics / text-encoding)

A list of student names is exported from one system and opened in another. Most names appear correctly, but every name containing an accented letter now shows a pair of meaningless symbols in that letter's place. What has gone wrong?

1. The accented letters were lost during the transfer and cannot return
2. The second system supports fewer names than the list contains
3. The file was damaged, since only part of its contents survived
4. The two systems disagree on how letters are represented as numbers **(correct)**

**Answer:** 4

**Explanation:** Text is stored as numbers, and reading it back requires knowing which scheme assigned them. The plain letters agree across common schemes, which is why most names survived, while the accented ones differ and are misread. The damage answer is the tempting one, because the result looks like corruption, but corruption does not politely confine itself to accented characters. The original bytes are intact and reappear once the file is opened as the encoding it was written in, so nothing has been lost.

## Question 9 (hard / analyze / computer-basics / compression)

A student zips a folder of plain text files, 100 MB in total, and the archive comes out at about 20 MB. He then zips a folder of photographs, also 100 MB, and that archive comes out at about 98 MB. Why did the second folder barely shrink?

1. The photographs are already stored in a compressed form **(correct)**
2. Compression works on written language but not on other data
3. The archive tool skips any file above a certain size limit
4. Photographs are stored in one piece and cannot be broken up

**Answer:** 1

**Explanation:** Compression earns its saving from repetition, and text is full of it. Common photograph formats have already had that redundancy squeezed out when the picture was saved, so a second pass finds almost nothing left to remove. The language answer is the tempting one, because text really is the case where compression shines, but it draws the wrong boundary: uncompressed image data compresses perfectly well. No size limit is being applied, since both folders were the same size and one of them shrank.

## Question 10 (medium / analyze / computer-basics / network-performance)

During a video call from a hostel room, the student can see and hear the other person perfectly, but they report that her picture is frozen and blocky. Her connection is otherwise fine and web pages load quickly. What does this suggest?

1. Her camera is faulty, which is why only her picture is affected
2. Her connection sends data outward far more slowly than it receives **(correct)**
3. The other person's connection is at fault, since they see the problem
4. Video calls always favour whoever joined the call first

**Answer:** 2

**Explanation:** Home and hostel connections are usually asymmetric, with much less capacity for sending than for receiving. Everything she receives -- their video, web pages -- arrives on the ample side, while her own video has to climb out through the narrow one, so hers is the picture that suffers. Blaming the other end is the tempting answer, because they are the ones reporting it, but the fault shows in the direction her data travels. A faulty camera would look wrong locally too, and joining order confers nothing.

## Question 11 (easy / understand / computer-basics / caching)

A student opens a news site and it takes a few seconds to appear. She closes the tab and opens the same page again a minute later, and this time it appears almost at once, even though her connection has not changed. What best explains the difference?

1. The site gives returning visitors priority over first-time visitors
2. The connection speeds up once it has been used for a short while
3. The page was left running in the background after the tab closed
4. The browser kept parts of the page and reused them the second time **(correct)**

**Answer:** 4

**Explanation:** Browsers keep a copy of things unlikely to have changed, such as images and layout files, and reuse them instead of fetching them again, so the second visit involves far less to collect. The background answer is the tempting one, because the page does reappear as though it never left, but closing a tab ends it; what persists is the stored copy, not the running page. Sites do not rank visitors this way, and a connection does not get faster through use.

## Question 12 (easy / apply / computer-basics / how-the-web-works)

A student cannot open one particular website; the browser reports that the server did not respond. Every other site she tries opens normally, and her messaging app is still receiving messages. What is the most reasonable conclusion?

1. Her internet connection has failed and needs to be reconnected
2. Her browser needs reinstalling, as it can no longer reach servers
3. Her connection is working and the problem lies at that one site **(correct)**
4. The website has been permanently removed from the internet

**Answer:** 3

**Explanation:** Her machine is plainly reaching the network, since other sites open and messages arrive, so the failure is specific to the one server she cannot reach. The failed-connection answer is the tempting one, because that is what most people assume when anything fails to load, but the working traffic is direct evidence against it. A browser that reaches every other site is not broken, and a single unresponsive server is far more often a temporary outage than a permanent removal.

## Question 13 (easy / understand / computer-basics / software-and-platforms)

A bank offers both a mobile app and a website. A customer checks her balance on the app, then opens the website on a lab computer, and sees exactly the same balance. What does this tell her about the two?

1. The website is a copy of the app that is refreshed each night
2. They are two front ends onto the same underlying bank records **(correct)**
3. The app sent her balance to the website when she signed in there
4. Each keeps its own record, and the two happened to agree today

**Answer:** 2

**Explanation:** The app and the website are two ways of presenting the same data, which the bank holds centrally; neither owns the balance. The nightly-copy answer is the tempting one, because syncing between systems is a real practice, but a copy refreshed nightly could not guarantee agreement moments apart. Separate records that agree by coincidence would make the figures untrustworthy, and the app cannot send anything to a lab computer it has no connection to.

## Question 14 (medium / understand / computer-basics / platforms-and-compatibility)

A student downloads a program built for Windows laptops and tries to run it on her Android phone. The file transfers to the phone without any error, but the phone offers no way to run it. Why not?

1. A program built for one operating system cannot run on another **(correct)**
2. The phone has too little storage to hold a laptop program
3. The file was altered during the transfer and is no longer valid
4. Programs run only on the machine that downloaded them first

**Answer:** 1

**Explanation:** A program is written against the facilities of one operating system and the instruction set beneath it, and a different platform offers neither, so there is nothing on the phone that knows how to start the file. The corrupted-transfer answer is the tempting one, because a file that will not open often is damaged, but the transfer completed without error and the same file runs on any Windows laptop. Storage is not the constraint, and files are not bound to the machine that downloaded them.

## Question 15 (medium / analyze / computer-basics / software-installation)

A student copies an installed program's whole folder from a lab machine onto a pen drive and pastes it onto his own laptop. Some parts of the program work, but it fails whenever it tries to use a saved setting or a system feature. What has he missed?

1. The program must be copied while it is closed, rather than while running
2. The copy left behind the folder holding the program's own documents
3. Installing also registers the program with the system and sets it up **(correct)**
4. The pen drive dropped some files, since it holds less than the disk

**Answer:** 3

**Explanation:** Installing is more than placing files in a folder: it records the program with the operating system, writes its settings, and puts supporting pieces where the system expects them, and none of that travels in a copied folder. The half-working symptom is the clue, since a program that was merely incomplete would rarely start at all. The documents answer is the tempting one, because missing saved settings does suggest a missing folder, but that is a consequence of skipping the installation rather than a separate oversight.
