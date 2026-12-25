# Digital Hygiene and Computing Concepts - MCQ

Baseline Test for Non-GenAI Sophomores (v2026) - Section 5.
Pool of 30 questions; 10 to be selected for the paper, 1 mark each.
Assumes no dedicated web development or database exposure.

Questions 1-5 and 11-20 cover digital hygiene; 6-10 and 21-30 cover computing concepts.

## Question 1 (medium / analyze / phishing-and-social-engineering)

A freelance wedding photographer receives an email that appears to come from the payment platform she invoices clients through. It says a payout has been placed on hold and that she must confirm her details within 12 hours. The sender name reads "Payments Team", the platform's logo sits at the top, the message greets her by her actual account ID, and the link is displayed as the platform's own web address. Hovering over it shows that the link opens payouts-verify.co. Which single detail is the strongest evidence of phishing?

1. The deadline of 12 hours puts her under pressure to act quickly
2. The logo could have been copied from the platform's own website
3. The link text and the address it actually opens are different **(correct)**
4. The mail quotes her account ID, which the platform would not do

**Answer:** 3

**Explanation:** A link whose displayed text disagrees with its real destination has no innocent explanation; it exists only to make the reader believe they are going somewhere they are not, so it is decisive on its own. The deadline is the tempting answer and it is weaker evidence: urgency is common in phishing but genuine administrative mail also carries deadlines, so on its own it proves nothing. A logo can be copied by anyone, which makes its presence uninformative rather than incriminating. The account ID is not evidence of fraud at all, since the platform legitimately knows it and attackers often obtain such details from leaked lists.

## Question 2 (medium / understand / authentication-and-passwords)

A recipe website is breached and its list of user passwords leaks publicly. A baker had reused the same password on his email account, but that email account also asks for a six-digit code from an authenticator app at every new sign-in. Someone downloads the leaked list and tries his email address. What is the likely outcome, and why?

1. Blocked: the attacker has the password but not the authenticator app **(correct)**
2. Blocked: providers cancel any password that appears in a public breach
3. In: a leaked password defeats any further check the account may have
4. In: the six-digit code is calculated from the account password itself

**Answer:** 1

**Explanation:** Multi-factor authentication works precisely because the factors come from different sources: knowing the password does not put the attacker's hands on the phone holding the authenticator app. The automatic-cancellation answer is the tempting one, because some providers really do force resets after well-publicised breaches, but that is a reaction that depends on the provider noticing and would not help in the window before anyone notices, so it is not what blocks the attempt here. The last option misstates the mechanism: authenticator codes are derived from a separate shared secret and the current time, and change every thirty seconds regardless of the password.

## Question 3 (hard / analyze / secure-connections-and-public-networks)

A market trader signs in to her bank over the free Wi-Fi in an airport lounge, a network anyone can join without a password. The bank's address begins with https and the browser shows a padlock. A fellow traveller warns her that anybody else in the lounge can read her banking password, because the network itself is unencrypted. What is the most accurate assessment of that warning?

1. Right: an open network has no encryption, so everything on it is readable
2. Right: the padlock covers the bank's pages, not what she types into them
3. Wrong: each device on a Wi-Fi network gets a channel others cannot read
4. Wrong: the browser and the bank encrypt the exchange between themselves **(correct)**

**Answer:** 4

**Explanation:** There are two separate layers of protection here, and confusing them is the whole point of the question. The Wi-Fi network genuinely is unencrypted, but the browser and the bank encrypt the conversation between themselves before it is handed to the network, so an eavesdropper sees scrambled bytes plus the fact that a connection to the bank exists. The first option is the tempting one because its premise is correct: the network really has no encryption. Its conclusion still fails, because encryption at the network layer is not the only encryption available. The padlock covers traffic in both directions, and Wi-Fi does not give devices private channels, so the remaining options are wrong on the facts.

## Question 4 (easy / understand / updates-and-patching)

The manager of a physiotherapy clinic keeps postponing the operating system security updates on the reception computers, reasoning that "updates only add features nobody asked for, and these machines already run antivirus software." What is the main flaw in that reasoning?

1. Antivirus licences lapse each year, leaving the machines unprotected
2. Antivirus blocks malware but leaves the weakness itself in place **(correct)**
3. Security fixes always ship separately, so this update carried none
4. Postponing operating system updates voids the hardware warranty

**Answer:** 2

**Explanation:** A security update rewrites the flawed code so that the weakness no longer exists. Antivirus works differently: it watches for malicious programs arriving, and it leaves the underlying flaw in place for the next attacker to try. The two are complementary, not interchangeable, which is why running one is not an argument for skipping the other. The claim that security and feature updates always arrive separately is false; vendors routinely bundle them, which is exactly how a postponed "feature" update leaves a machine exposed. Licence expiry and warranties are real administrative concerns but say nothing about the security logic being challenged.

## Question 5 (medium / analyze / backups-and-data-loss)

A wedding photography studio keeps the only copy of its client shoots on one server. To be safe, it also keeps a second folder on that same server which is continuously synchronised, so every change to the first folder appears in the second within seconds. Ransomware then encrypts the server. Why does the synchronised folder fail to serve as a backup?

1. Mirrored copies are compressed and cannot be opened after an incident
2. An hourly schedule instead of a continuous one would have saved it
3. The mirror copied the encryption across like any other change **(correct)**
4. Mirroring copies names and folder structure but not the file contents

**Answer:** 3

**Explanation:** Synchronisation is designed to make two locations identical, which means it faithfully propagates damage as well as useful edits. A backup is a different idea: it preserves an earlier state, kept somewhere the current attack cannot write to. The hourly-schedule answer is the tempting one, and it does capture something real, since a delay would leave a short window before the damage propagates. It is still the wrong diagnosis, because the copy sits on the same server that has just been encrypted, so a slower schedule only changes how quickly it is lost. The other two options simply misdescribe what synchronisation does.

## Question 6 (easy / understand / client-server-architecture)

A gym chain's app lets members see which classes they are booked into. The app on the phone draws the screen and shows a button; when the button is tapped, the member's bookings appear a moment later. The bookings themselves are held on a machine in the chain's data centre. In client–server terms, which description of the two sides is correct?

1. The phone app is the client and the data centre machine is the server **(correct)**
2. The phone app is the server and the data centre machine is the client
3. Both act as servers, since both hold a copy of the booking list
4. Neither role applies until the member has logged in to the app

**Answer:** 1

**Explanation:** The roles are defined by the direction of the request: whoever asks is the client and whoever answers is the server. The phone app initiates the request when the button is tapped, and the data centre machine responds, so the mapping follows directly. The second option is the tempting one because the app does present something to a person, but presenting a screen to a human is not the same as answering a request from another machine. The third option fails because the phone only received figures to display and does not hold the authoritative copy. Logging in is a separate concern from the client–server relationship, which already exists at the first request.

## Question 7 (medium / understand / client-server-architecture)

Over lunch, a newly hired office assistant insists that a "server" must be a physically large, expensive machine kept in an air-conditioned room, and that an ordinary laptop can therefore never be one. Which statement most accurately corrects this belief?

1. A server needs at least sixteen processor cores to qualify as one
2. A machine is a server only while it is reachable from the internet
3. Clients and servers are told apart by the operating system they run
4. Any machine that answers requests from others is acting as a server **(correct)**

**Answer:** 4

**Explanation:** Client and server describe what a machine is doing in a particular exchange, not what it costs or where it sits. A laptop running a program that answers requests from phones on the same Wi-Fi is a server for that exchange, and the same laptop is a client the moment it loads a web page. The internet-reachability option is the tempting one, since most servers people encounter are on the internet, but a machine serving requests inside a closed office network never touches the internet and is still a server. Core counts and operating systems are ordinary engineering choices that follow from expected load, not definitions.

## Question 8 (medium / understand / how-networked-requests-work)

When someone types a website's name into a browser, the machine has to turn that human-readable name into a numeric address before any page can be requested. Which statement best describes what that step accomplishes?

1. It converts the page's contents into a form the browser can display
2. It finds the address of the machine that should receive the request **(correct)**
3. It conceals the site's name from anyone watching the connection
4. It fetches a local copy of the site so the network is not needed again

**Answer:** 2

**Explanation:** Names such as example.com exist for human memory; the network itself moves traffic using numeric addresses, so a lookup has to translate one into the other before a request can be delivered. Nothing about the site's content has been touched at this stage, and no page has been requested yet, which rules out the first and last options. The concealment answer is the tempting one because privacy is a genuine concern around these lookups, but the lookup translates a name; it does not conceal it, and in its ordinary form it is one of the more visible parts of a connection.

## Question 9 (medium / apply / client-server-architecture)

A chef adds an expensive knife to a wishlist in a shopping app on his phone. That evening he signs in to the same account through a browser on a public library computer he has never used before, and the knife is already in the wishlist there. What does this most reliably tell you about where the wishlist is kept?

1. The phone and the library computer exchanged the wishlist directly
2. Each installation holds its own copy, and the two happened to agree
3. The browser rebuilt the wishlist from files the phone had cached
4. The service's servers hold the wishlist and both devices request it **(correct)**

**Answer:** 4

**Explanation:** The library computer had never been used with this account and had no contact with the phone, yet it produced up-to-date data, so the data must have come from a shared location that both devices can reach. That shared location is the service's server, and the devices are clients displaying what they are given. Direct device-to-device exchange is the tempting answer because it feels like the phone "sent" the book across, but the two devices were never introduced to each other and the phone may well have been asleep. Independent copies could not have agreed on a change made minutes earlier, and the library browser has no access to another device's cached files.

## Question 10 (hard / analyze / client-server-architecture)

A courier cannot load his company's parcel tracking site from the depot; the browser reports that it cannot reach the server. Before blaming the company's system, which single check most directly separates a problem at the server from a problem on his own side?

1. Reloading the same page several times in the same browser
2. Clearing the browser's stored site data and trying again
3. Opening the same tracking site over mobile data on his phone **(correct)**
4. Opening a different website in the browser on the depot Wi-Fi

**Answer:** 3

**Explanation:** A useful test holds one thing constant and changes the other. Keeping the destination fixed while changing the network isolates the server: if the tracking site loads over mobile data, the server is answering and the fault lies on the depot side, and if it fails there too, the server is the prime suspect. Opening a different website is the tempting answer, and it does prove that the connection carries traffic at all, but it leaves the two most likely explanations standing, namely that the depot network blocks or cannot route to this particular destination. Reloading and clearing stored data address a stale page, which is not what a cannot-reach-the-server message describes.

## Question 11 (medium / analyze / authentication-and-passwords)

Told to stop reusing passwords, a tattoo artist adopts a system: one strong base phrase, with the name of the site added to it. His bank password and the password for his supplier's ordering site are therefore different strings, but they differ only by a few letters. Why does this fall short of using genuinely different passwords?

1. The scheme works, since every password it produces is unique
2. Anyone holding one password can read the pattern and derive the rest **(correct)**
3. Long passwords are weaker in practice because they are mistyped more
4. Sites reject any password that contains the site's own name in it

**Answer:** 2

**Explanation:** The uniqueness answer is the tempting one, and it is literally true, which is exactly why the scheme feels safe. Uniqueness is not the goal, though; independence is. The purpose of not reusing passwords is that a leak at one careless site should reveal nothing about any other account, and a visible pattern hands the attacker every other password from the one they already have. Attackers who work through breach lists try obvious variations as a matter of routine. A password manager solves this properly by generating unrelated passwords, so nothing has to be memorable or patterned.

## Question 12 (easy / understand / malware-and-untrusted-media)

A receptionist at a veterinary clinic finds an unlabelled USB drive on a chair in the waiting room and plugs it into the clinic computer to look for a file naming its owner. Why is this a poor idea from a security standpoint?

1. It is safe as long as she reads the file names and opens nothing
2. Reading a drive on a second machine erases the data it is holding
3. An unknown drive draws more power than a standard port supplies
4. Even previewing a file on it can run code she never chose to run **(correct)**

**Answer:** 4

**Explanation:** Plugging in unknown media hands an unknown party a foothold on the machine. The read-only-the-names answer is the tempting one because looking feels passive, but it is not: file names are text chosen by whoever prepared the drive, generating a preview or thumbnail requires the system to parse the file itself, and a device can even announce itself as a keyboard and type commands. Dropping drives where curious people will find them is a long-established tactic, which is why the right response is to hand it to the practice manager rather than investigate it personally.

## Question 13 (easy / understand / permissions-and-least-privilege)

A delivery rider installs a free torch application on his phone. It refuses to start until it is granted permission to read his contact list and use the microphone. Which response best reflects good digital hygiene?

1. Decline: a torch has no use for contacts or for the microphone **(correct)**
2. Grant them, since the app store screens out anything harmful
3. Grant them, since an app cannot run with a permission refused
4. Grant them now and withdraw them once it has been installed

**Answer:** 1

**Explanation:** The useful test is whether a permission is plausibly needed for what the application claims to do, and contacts and microphone have no bearing on switching on a light. The store-review answer is the tempting one, since review processes are real, but they screen for outright malice and cannot judge whether a particular user should hand over a particular set of data. Applications frequently run with permissions declined, and permissions are enforced whenever the data is actually accessed rather than once at installation, so the remaining options misdescribe how the system behaves.

## Question 14 (medium / apply / phishing-and-social-engineering)

A florist receives a call from someone claiming to be from her bank's fraud team. The caller already knows her full name, the last four digits of her card, and a payment she made that morning to a named flower wholesaler. To "block the fraudulent transaction", the caller asks her to read out the six-digit code the bank has just sent to her phone. What should she conclude?

1. Genuine: only the bank could know about that morning's purchase
2. Safe enough if she reads out only the first three digits of it
3. Fraudulent: nobody acting for the bank needs to hear that code **(correct)**
4. Genuine: the code came from the bank and belongs to this call

**Answer:** 3

**Explanation:** A one-time code is a secret shared between the account holder and the bank, and the bank's own systems already know it, so a genuine employee has no reason to ask for it. Anybody who does ask is trying to complete an action that the code is there to authorise. The insider-knowledge answer is the tempting one, and it is the entire point of the technique: such details circulate through breached merchant records and are recited early in the call precisely to buy trust. Reading out part of the code still narrows the remaining possibilities dramatically and is not a safe compromise.

## Question 15 (hard / analyze / account-recovery-and-oversharing)

An account's recovery process asks for the name of the user's first pet and the street she grew up on. The same user's public social media carries several posts about the pet by name, and photographs captioned with that street. What is the security problem this creates?

1. Her published answers work as a second password to the account **(correct)**
2. Choosing a stronger main password removes the problem entirely
3. The stored answers are encrypted, so public posts make no difference
4. She has posted too little for the service to confirm her identity

**Answer:** 1

**Explanation:** Recovery questions are credentials in disguise: answering them correctly is treated as proof of identity, so answers that anyone can read are equivalent to a published password. The stronger-password answer is the tempting one, and it is the wrong response for an instructive reason, because the recovery route is designed to work when the password is unavailable and therefore bypasses it entirely. Encryption protects the stored copy against a breach of the provider and does nothing about an attacker who simply types the correct answer. The practical fix is to treat these answers as passwords and give unrelated ones.

## Question 16 (hard / analyze / malware-and-untrusted-media)

A freelance illustrator downloads a cracked copy of an expensive design tool from a file-sharing site. The installer completes, the tool opens, and every feature works normally for weeks. Why should the machine nonetheless be treated as compromised?

1. Unlicensed software slows down and eventually corrupts the system
2. The licence check will run in the end and the tool will stop working
3. Visiting file-sharing sites is unlawful in most jurisdictions
4. The installer ran with full privileges and chose what else to install **(correct)**

**Answer:** 4

**Explanation:** Installing software grants the installer permission to change the machine, and that permission is not limited to the program the user wanted. Whoever modified the installer decided what else it does. The stop-working answer is the tempting one because loss of the tool is the consequence people expect and it is a genuine risk, but it describes an inconvenience rather than the security failure. The reasoning to internalise is that the tool behaving perfectly is exactly the outcome an attacker wants: a visibly broken machine would prompt the user to reinstall. Legality is a real issue and a separate one.

## Question 17 (medium / understand / device-security-and-encryption)

An accountant's laptop is stolen from a café. It was signed in to the firm's email and had neither a screen lock nor disk encryption. The IT contractor advises that a screen lock alone would not have been sufficient. Why not?

1. A screen lock is bypassed by pressing the escape key several times
2. A screen lock covers only files created after it was switched on
3. The drive can be read on another machine without meeting the lock **(correct)**
4. Screen locks stop working once the battery has fully discharged

**Answer:** 3

**Explanation:** A screen lock guards the running session and assumes the attacker is limited to the keyboard. Physical possession removes that assumption: the drive can be taken out and attached to another machine, or the laptop can be started from external media, and in either case the login screen is simply never reached. Encryption changes the situation because the stored bytes are meaningless without the key. Both measures are worth having, since the lock covers the far more common case of a machine left unattended for a few minutes.

## Question 18 (hard / apply / account-recovery-and-oversharing)

A shopkeeper switches on two-step verification for the account his business depends on, but registers a mobile number he stopped using two years ago and an email address he no longer checks. Beyond the inconvenience of not receiving his own codes, what risk has he created?

1. A dormant number is reissued to somebody else, who then holds a way in **(correct)**
2. None: numbers and addresses that fall out of use are retired for good
3. The account deletes itself once its registered contacts stop replying
4. Two-step verification will not switch on with contacts that old

**Answer:** 1

**Explanation:** Mobile operators recycle numbers that have been dormant for a period, and providers release abandoned addresses, so a stale recovery contact does not merely stop working for its owner: it starts working for somebody else. Because that contact is trusted to prove identity, the new holder can request codes or a password reset and become the effective owner of the account. The permanent-retirement answer is the tempting one because it matches an intuition that an identifier belongs to a person forever, and it is simply not how allocation works. Reviewing registered recovery contacts periodically is the fix.

## Question 19 (medium / understand / network-and-device-configuration)

A family sets up a home Wi-Fi router. They choose a long, strong Wi-Fi password, but leave the router's own administration login at the default printed on its underside. Why is this still a meaningful weakness?

1. It is not: the strong Wi-Fi password keeps everyone off the router
2. Anyone already on the network can change the router's settings **(correct)**
3. Default administration logins stop being accepted after thirty days
4. The router will not reach the internet until the default is changed

**Answer:** 2

**Explanation:** The Wi-Fi password decides who may join the network; the administration login decides who may reconfigure it. Treating the first as covering the second is the tempting mistake, and it collapses as soon as anybody else is on the network, which in practice includes every guest given the password, every smart device in the house, and any one of those that is later compromised. Whoever reaches the settings can redirect traffic or open the router to the outside, so the two passwords protect genuinely different things. Routers do not expire default credentials or refuse service over them.

## Question 20 (medium / apply / data-disposal)

A taxi driver sells his old phone to a colleague. Before handing it over he goes through the gallery and the messaging app and deletes his photographs and conversations by hand. What is the most important step he has missed?

1. Deleting every item a second time so that the storage is overwritten
2. Removing the battery so that no charge is left inside the device
3. Nothing further: deleting an item by hand already removes it for good
4. Signing out of every account and then running a factory reset **(correct)**

**Answer:** 4

**Explanation:** Two separate problems remain after manual deletion. The accounts are still signed in, so the buyer inherits live access to mail, cloud storage and anything else the phone was trusted with, which matters more than any deleted file. Deletion also usually marks storage as reusable rather than erasing it, so recovery tools often retrieve what was removed. A factory reset on a modern phone discards the encryption key that protects the stored data, which renders the remnants meaningless, and signing out first ensures the device is released from the accounts.

## Question 21 (hard / analyze / network-performance)

Two flats in the same building are on the same internet plan. In Flat A a large file downloads at full speed, yet an online game feels sluggish, with a visible delay between a keypress and the result on screen. In Flat B files download slowly, but the same game feels immediate. What does this contrast illustrate?

1. Download speed and responsiveness are one measurement in two units
2. Games necessarily move more total data than file downloads do
3. Capacity per second and round-trip delay are separate properties **(correct)**
4. Flat B simply has the better connection of the two in every respect

**Answer:** 3

**Explanation:** Capacity and delay are independent. A high-capacity link with a long round trip moves large files quickly, because the file keeps flowing once it starts, while feeling unresponsive, because each individual exchange still waits out the delay. A low-capacity link with a short round trip behaves the opposite way, which is what Flat B shows. Treating the two as one measurement is the tempting error, encouraged by advertising that reduces a connection to a single speed figure. Games in fact send very little data; what they need is for that little to arrive promptly.

## Question 22 (medium / analyze / servers-and-load)

Tickets for a concert go on sale at 10 am. Between 10:00 and 10:20 the ticketing page is extremely slow or times out for practically everyone; by 11 am it opens instantly. The venue's internet connection and the buyers' own devices were unchanged throughout. What is the most likely explanation?

1. More requests arrived at once than the server could work on **(correct)**
2. The tickets were still being loaded and appeared only later
3. Every browser stored a broken copy of the page and reused it
4. Internet connections everywhere run slower in the morning

**Answer:** 1

**Explanation:** A server has a finite amount of work it can handle at once, and demand here was not spread out: everybody arrived within the same few minutes because the sale time had been advertised. Requests beyond that capacity queue, queuing turns into timeouts, and the symptom disappears along with the crowd, which matches the timeline exactly. The still-being-loaded answer is the tempting one because it also explains failure at 10 and success at 11, but it does not fit the evidence, since a page with nothing yet to show returns quickly rather than responding slowly. This is why ticketing systems are given extra capacity, or a waiting queue, for a sale of this kind.

## Question 23 (medium / understand / caching)

The first time a commuter opens a news site on her phone, the images take several seconds to appear. On later visits the same day they appear instantly, even though the site is hosted far away. Occasionally, though, she sees a headline she knows is out of date until she forces a refresh. Which single mechanism explains both observations?

1. The site sends smaller images to visitors it has seen before
2. The browser reuses a copy it already has instead of asking **(correct)**
3. Her connection grows faster as it is used through the day
4. The server is moved closer to visitors who return frequently

**Answer:** 2

**Explanation:** Reuse of a stored copy explains the speed and the staleness together, which is what makes it the right answer: the browser avoids the network entirely for items it already holds, and it cannot know that the original has changed until it asks again. A forced refresh is precisely an instruction to ignore the stored copy and fetch a new one. The other options each explain at most one of the two observations, and none of them explains why an old headline would appear at all.

## Question 24 (medium / understand / client-server-architecture)

Two hikers in a valley with no mobile signal transfer a large video from one phone to the other using a device-to-device sharing feature. A third member of the group objects that this is impossible, because "all data has to pass through a server." What is the accurate correction?

1. The feature stores the file on a server and delivers it later
2. Data moves without a server only if the file is under a megabyte
3. Both phones are clients, so only a preview was actually sent
4. One phone acted as the server for the other, with no third machine **(correct)**

**Answer:** 4

**Explanation:** Client and server are roles taken up within an exchange, not fixed hardware, so two phones can form a complete client–server pair between themselves over a direct link. The claim that everything must traverse a distant machine is the common misunderstanding here, encouraged by the fact that almost every app people use does reach one. The stored-and-delivered-later answer is the tempting one because deferred sync genuinely exists in other apps, but it cannot explain a transfer that completes immediately with no connectivity of any kind.

## Question 25 (easy / understand / local-and-remote-storage)

A chef photographs his handwritten recipes. Some photographs stay only in the phone's own storage, while others are synchronised to his online account. The phone is then stolen. Which statement correctly describes what he can recover?

1. Only the synchronised ones, which exist on the service's servers **(correct)**
2. Both sets, because photographs on a phone are always backed up
3. Neither set, because the account is tied to the stolen phone
4. Only the phone-only ones, which were never exposed to the network

**Answer:** 1

**Explanation:** Recoverability depends on whether a second copy exists somewhere the owner can still reach. Synchronisation creates exactly that, and the account is reachable from any device, so those photographs survive the loss of the hardware. Anything that existed only on the phone is gone with the phone. The always-backed-up answer is the tempting one because synchronisation is often switched on by default, but the question states that it applied to only some of the photographs, and defaults can be and often are turned off.

## Question 26 (hard / understand / how-networked-requests-work)

A shopkeeper in Chennai opens a page hosted on a server in Germany. Which description of what happens to her request is most accurate?

1. A line is reserved between her device and the German server
2. The server broadcasts its pages and her device picks one out
3. Pieces of the request are forwarded from one network to the next **(correct)**
4. The request reaches every server, and only the German one replies

**Answer:** 3

**Explanation:** Traffic is split into small units that are forwarded hop by hop, each hop choosing a reasonable next step towards the destination address, and no path is reserved in advance. This is what allows one connection to be shared by enormous numbers of conversations and to survive equipment failing along the way. The dedicated-line answer is the tempting one, both because a connection feels like a private pipe and because older telephone networks genuinely did reserve a circuit for each call. Broadcasting a site worldwide, or delivering every request to every machine, would not scale even slightly.

## Question 27 (hard / analyze / how-networked-requests-work)

A commuter leaves a train-status page open on her screen. Twenty minutes later it still shows the old status; only when she reloads does the current status appear. A friend concludes that the server is broken. What is the more likely explanation?

1. The page shows what the server sent when it was last asked **(correct)**
2. The server is at fault: it should send changes to open pages
3. The page has expired and she must sign in again to see updates
4. Twenty minutes is too short for the status to have changed

**Answer:** 1

**Explanation:** The basic pattern is that a client asks and a server answers; the answer describes the world at that instant and does not update itself afterwards. Pages that do refresh on their own, such as live score pages, achieve it by repeatedly asking in the background or by holding a channel open, which is extra work a page has to be designed to do. The broken-server answer is the tempting one because plenty of familiar pages behave that way, so the exception is mistaken for the rule. Nothing in the described behaviour points to an expired session, and status information certainly changes within twenty minutes.

## Question 28 (medium / understand / access-control)

A bank's website lets every customer sign in with their own account number and password. A customer signs in successfully, but when he alters the address to point at another customer's statement, the site refuses to show it. Which pair of ideas does this illustrate?

1. Encryption and compression: the statement has been compressed
2. Backup and recovery: that statement sits only in a backup
3. Capacity and delay: the statement is too large to send him
4. Identity and permission: signing in settles only the first **(correct)**

**Answer:** 4

**Explanation:** Signing in answers the question of identity. What follows is a distinct decision about permissions, made per request, and it is what stops a genuinely authenticated user from reaching data that is not theirs. Collapsing the two is the classic error, and it produces systems in which anyone who can log in can see everything. Notice also that the refusal has to come from the server: hiding a link in the interface would not have prevented the customer from asking for the page directly, which is what he did here.

## Question 29 (hard / analyze / access-control)

A food delivery app disables its Pay button whenever the amount exceeds the customer's wallet balance, so an over-limit payment cannot be submitted from the app itself. The developer argues that the server therefore does not need to check the balance again. Why is that argument unsound?

1. The server checks the balance anyway in order to display it
2. Disabled buttons behave unreliably on some older phones
3. The request can be sent without going through the app at all **(correct)**
4. Checking the same rule twice finishes faster than checking once

**Answer:** 3

**Explanation:** The app runs on a device the user controls, and the server has no way to confirm that the request in front of it came from an unmodified app rather than from a tool that simply sends the same request with a different number. Enforcing a rule in the app therefore means trusting the very party the rule is meant to constrain. The display-the-balance answer is the tempting one, since the server genuinely is involved and does send the figure, but sending a number for display is not the same as refusing a payment. The app-side check remains worth keeping, for immediate feedback rather than for enforcement.

## Question 30 (medium / understand / sessions-and-identity)

A shop assistant signs in to an app once. She then closes it, restarts her phone, and opens the app again a week later, and is still signed in without retyping her password. What best explains this?

1. The server recognises the phone's hardware and asks nothing more
2. The app holds a token issued at sign-in and sends it each time **(correct)**
3. The password is stored in readable form and submitted for her
4. Nobody is ever signed out, so one sign-in covers all users

**Answer:** 2

**Explanation:** The app holds a credential issued at sign-in and sends it with each request, which is why the server keeps recognising her without the password being involved again. The stored-password answer is the tempting one because the outcome looks identical from the outside, and the difference matters a great deal: a token can be given a lifetime and can be cancelled by the server, which is exactly what the "sign out of all devices" option does, whereas a stored password could not be withdrawn remotely and would expose the password itself if the device were compromised. Hardware alone is not treated as proof of identity.
