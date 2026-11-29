# Unit 3: Physical Layer & Data Transmission

## Set 1

### CN - MCQ - 3.1.1
Difficulty: Easy
Topic: Digitising a voice signal

A phone turns a continuous voice signal into numbers before sending it. Which two steps does this involve?

A. Modulation and multiplexing
B. Filtering and regeneration
C. Sampling and quantisation
D. Encoding and amplification

Answer: C

Explanation: Sampling measures the signal at regular moments, and quantisation rounds each measurement to one of a fixed set of levels. The levels are then stored as binary numbers.

### CN - MCQ - 3.1.2
Difficulty: Medium
Topic: Falling Wi-Fi link rate

A laptop's Wi-Fi link rate falls in steps as the user walks away from the access point. What is the radio doing?

A. Using fewer bits per symbol
B. Raising its carrier frequency to compensate
C. Sending each bit with a larger voltage
D. Slowing its symbol rate to half speed

Answer: A

Explanation: A weaker signal has less margin over noise, so closely spaced symbols can no longer be told apart. The radio steps down to a scheme with fewer, more widely spaced symbols, which carries fewer bits per symbol.

### CN - MCQ - 3.1.3
Difficulty: Medium
Topic: Highest rate of a noiseless channel

A noiseless channel has a bandwidth of 3,000 Hz, and the signal uses 4 levels. What is the highest bit rate it can carry?

A. 48,000 bps
B. 24,000 bps
C. 12,000 bps
D. 6,000 bps

Answer: C

Explanation: A noiseless channel carries at most 2 × 3,000 = 6,000 symbols per second. Four levels give 2 bits per symbol, so the limit is 6,000 × 2 = 12,000 bps.

### CN - MCQ - 3.1.4
Difficulty: Hard
Topic: Longest working fibre link

A fibre link starts with a 0 dBm signal, and the receiver needs at least -30 dBm. Two connectors lose 1 dB each, and the fibre loses 0.2 dB per km. What is the longest link that works?

A. 130 km
B. 140 km
C. 150 km
D. 160 km

Answer: B

Explanation: The loss allowed is 0 - (-30) = 30 dB. The connectors use 2 dB, leaving 28 dB for the fibre, and 28 ÷ 0.2 = 140 km.

### CN - MCQ - 3.1.5
Difficulty: Medium
Topic: Power left after two cables

Two cables are joined end to end and lose 10 dB and 20 dB. What fraction of the transmitted power reaches the far end?

A. 1/30
B. 1/200
C. 1/1,000
D. 1/2,000

Answer: C

Explanation: Losses in decibels add, so the total loss is 10 + 20 = 30 dB. Every 10 dB divides the power by 10, so 30 dB leaves 1/1,000.

### CN - MCQ - 3.1.6
Difficulty: Medium
Topic: Bit rate of one voice call

Voice has a highest frequency of 4 kHz and must be sampled at least twice per cycle of that frequency. Each sample uses 8 bits. What bit rate does one voice call need?

A. 128 kbps
B. 64 kbps
C. 32 kbps
D. 8 kbps

Answer: B

Explanation: Sampling at twice the highest frequency gives 2 × 4,000 = 8,000 samples per second. At 8 bits each, the bit rate is 8,000 × 8 = 64,000 bps, or 64 kbps.

### CN - MCQ - 3.1.7
Difficulty: Hard
Topic: Nyquist and Shannon together

A noisy channel of 3 kHz bandwidth has a signal-to-noise ratio of 7, as a plain ratio. The transmitter uses 16 signal levels. What is the highest bit rate it can reliably achieve?

A. 9 kbps
B. 18 kbps
C. 21 kbps
D. 24 kbps

Answer: A

Explanation: Nyquist allows 2 × 3,000 x log2(16) = 24,000 bps, but noise limits the channel to 3,000 x log2(1 + 7) = 3,000 × 3 = 9,000 bps. The lower of the two limits applies, so the answer is 9 kbps.

### CN - MCQ - 3.1.8
Difficulty: Easy
Topic: When bit rate equals baud rate

When is the bit rate of a link equal to its baud rate?

A. Each symbol carries one bit
B. The bandwidth is measured in hertz
C. The channel has no noise at all
D. The signal uses four voltage levels

Answer: A

Explanation: Bit rate is the baud rate multiplied by the bits each symbol carries. The two are equal only when each symbol carries a single bit.

### CN - MCQ - 3.1.9
Difficulty: Easy
Topic: Cable for a noisy yard

Two buildings 5 km apart sit in a yard full of electrical machinery. Which cable suits the link best?

A. Unshielded twisted-pair copper
B. Coaxial copper cable
C. An infrared link between windows
D. Single-mode optical fibre

Answer: D

Explanation: Optical fibre is immune to electrical interference and loses very little signal, so single-mode fibre can span kilometres even in a noisy yard.

### CN - MCQ - 3.1.10
Difficulty: Easy
Topic: Problem of long runs of zeros

In NRZ-L, a 1 is a high voltage and a 0 is a low voltage. What problem does a long run of zeros cause?

A. The zeros are mistaken for noise
B. The signal power falls to zero
C. The bit rate on the line doubles
D. The receiver loses bit timing

Answer: D

Explanation: With no changes in the signal, the receiver has nothing to align its clock to. After a long flat run it cannot tell how many bits went by.

## Set 2

### CN - MCQ - 3.2.1
Difficulty: Easy
Topic: Digital file over radio

Wi-Fi sends a digital file using radio waves. Which pair describes this?

A. Digital data, analog signal
B. Analog data, digital signal
C. Digital data, digital signal
D. Analog data, analog signal

Answer: A

Explanation: A file is digital data, but radio is an analog medium, so the bits are carried by a continuously varying radio wave.

### CN - MCQ - 3.2.2
Difficulty: Medium
Topic: Smeared pulses on a cable

Pulses sent along a cable arrive smeared, so each overlaps the next, and raising the transmit voltage does not help. What is the most effective change?

A. Send the pulses at a lower rate
B. Use a thinner cable
C. Amplify the signal at the receiver
D. Make the pulse edges sharper

Answer: A

Explanation: A limited-bandwidth cable removes the high-frequency parts that make edges sharp, so pulses spread out. Sending them further apart in time gives each one room to fade before the next arrives.

### CN - MCQ - 3.2.3
Difficulty: Hard
Topic: Least signal-to-noise ratio needed

A 1 MHz channel must carry 5 Mbps with arbitrarily few errors. What is the least signal-to-noise ratio, as a plain ratio, that makes this possible?

A. 32
B. 31
C. 15
D. 5

Answer: B

Explanation: Carrying 5 Mbps over 1 MHz needs log2(1 + SNR) = 5, so 1 + SNR = 2^5 = 32. The least ratio is 32 − 1 = 31.

### CN - MCQ - 3.2.4
Difficulty: Easy
Topic: Why wire pairs are twisted

Why are the two wires in a twisted pair twisted together?

A. It helps the signal travel faster
B. It makes each wire thicker and stronger
C. Interference hits both wires equally
D. It lets the cable carry light signals

Answer: C

Explanation: Interference from outside affects both twisted wires almost equally. The receiver looks at the difference between them, so the interference cancels.

### CN - MCQ - 3.2.5
Difficulty: Medium
Topic: Signalling rate of Manchester coding

Manchester coding is used to send 10 Mbps of data. How many signal elements per second must the line carry?

A. 5 million
B. 10 million
C. 20 million
D. 40 million

Answer: C

Explanation: Manchester uses two signal elements for every bit, one in each half of the bit time. Ten million bits per second therefore need 20 million signal elements per second.

### CN - MCQ - 3.2.6
Difficulty: Medium
Topic: Line rate with block coding

A 4B/5B code turns every 4 data bits into 5 line bits. What line rate carries 100 Mbps of data?

A. 200 Mbps
B. 125 Mbps
C. 120 Mbps
D. 100 Mbps

Answer: B

Explanation: Each 4 data bits become 5 line bits, so the line carries 5/4 as many bits as the data. That is 100 × 5 ÷ 4 = 125 Mbps.

### CN - MCQ - 3.2.7
Difficulty: Easy
Topic: What baud rate counts

What does the baud rate of a link count?

A. Bytes sent per second
B. Bits sent per second
C. Cycles of the channel per second
D. Symbols sent per second

Answer: D

Explanation: A symbol is one distinguishable state of the signal held for a fixed interval. The baud rate is the number of symbols sent each second.

### CN - MCQ - 3.2.8
Difficulty: Hard
Topic: Symbols behind a modem rate

A modem sends 14,400 bps at 2,400 baud. How many distinct symbols does it use?

A. 16
B. 32
C. 64
D. 256

Answer: C

Explanation: Each symbol carries 14,400 ÷ 2,400 = 6 bits. Six bits can distinguish 2^6 = 64 symbols.

### CN - MCQ - 3.2.9
Difficulty: Medium
Topic: Capacity of a noisy channel

A channel has a bandwidth of 4 kHz and a signal-to-noise ratio of 15, as a plain ratio. What is its maximum bit rate?

A. 8,000 bps
B. 16,000 bps
C. 32,000 bps
D. 60,000 bps

Answer: B

Explanation: Capacity = 4,000 x log2(1 + 15) = 4,000 × 4 = 16,000 bps.

### CN - MCQ - 3.2.10
Difficulty: Easy
Topic: Bandwidth of a telephone line

A telephone line passes frequencies from 300 Hz to 3,400 Hz. What is its bandwidth?

A. 300 Hz
B. 3,100 Hz
C. 3,400 Hz
D. 3,700 Hz

Answer: B

Explanation: Bandwidth is the difference between the highest and lowest frequencies passed, which is 3,400 − 300 = 3,100 Hz.

### CN - MCQ - 3.2.11
Difficulty: Easy
Topic: Property changed by FSK

Which property of the carrier wave does frequency shift keying change?

A. Its amplitude
B. Its phase
C. Its amplitude and phase together
D. Its frequency

Answer: D

Explanation: FSK sends one tone for a 1 and a different tone for a 0, so the information is in which frequency is used.

### CN - MCQ - 3.2.12
Difficulty: Hard
Topic: Round trip via a satellite

A request goes up to a geostationary satellite 36,000 km away and down to a ground station, and the reply returns by the same route. At 300,000 km per second, what is the least time for the request and reply?

A. 120 ms
B. 240 ms
C. 480 ms
D. 960 ms

Answer: C

Explanation: The journey has four legs of 36,000 km, a total of 144,000 km. At 300,000 km per second this takes 144,000 ÷ 300,000 = 0.48 s, which is 480 ms.

### CN - MCQ - 3.2.13
Difficulty: Medium
Topic: Flat line under NRZI

In NRZI a 1 makes the level change and a 0 leaves it unchanged. Which data still gives a long flat line?

A. Pairs of ones and zeros
B. A long run of ones
C. Alternating ones and zeros
D. A long run of zeros

Answer: D

Explanation: A 0 produces no change, so a long run of zeros leaves the line at one level for the whole run. Ones flip the level every time, so they keep the signal moving.

### CN - MCQ - 3.2.14
Difficulty: Hard
Topic: Rate lost falling back to QPSK

A radio uses 16-QAM at 5 million symbols per second. After the user moves farther away it falls back to QPSK at the same symbol rate. By how many Mbps does the data rate fall?

A. 20 Mbps
B. 15 Mbps
C. 10 Mbps
D. 5 Mbps

Answer: C

Explanation: 16-QAM carries 4 bits per symbol, so 5 × 4 = 20 Mbps. QPSK carries 2 bits per symbol, so 5 × 2 = 10 Mbps. The rate falls by 20 − 10 = 10 Mbps.

### CN - MCQ - 3.2.15
Difficulty: Easy
Topic: Limit for a noisy channel

A channel is very noisy. Which result gives its maximum data rate?

A. The baud rate multiplied by two
B. Shannon's capacity formula
C. Nyquist's formula for noiseless channels
D. The carrier frequency divided by two

Answer: B

Explanation: Shannon's formula combines bandwidth with the signal-to-noise ratio, so it gives the limit of a noisy channel.

### CN - MCQ - 3.2.16
Difficulty: Medium
Topic: Reason for a carrier wave

Why are data signals placed on a high-frequency carrier before radio transmission?

A. High-frequency antennas can be small
B. Carriers remove noise from the data
C. High frequencies carry more bits per symbol
D. A carrier makes the data digital

Answer: A

Explanation: An efficient antenna is about a quarter of the wavelength, so a low-frequency signal would need an antenna kilometres long. Shifting the signal onto a high-frequency carrier makes antennas small enough to build.

### CN - MCQ - 3.2.17
Difficulty: Easy
Topic: Symbol limit of a noiseless channel

A noiseless channel has a bandwidth of 5 kHz. What is the highest number of symbols per second it can carry?

A. 5,000
B. 10,000
C. 20,000
D. 25,000

Answer: B

Explanation: A noiseless channel can carry at most twice its bandwidth in symbols per second, which is 2 × 5,000 = 10,000.

### CN - MCQ - 3.2.18
Difficulty: Medium
Topic: Bit rate from symbol rate

A modem sends 2,400 symbols per second using 16 different symbols. What is its bit rate?

A. 2,400 bps
B. 4,800 bps
C. 9,600 bps
D. 38,400 bps

Answer: C

Explanation: Sixteen symbols carry log2(16) = 4 bits each. The bit rate is 2,400 × 4 = 9,600 bps.

### CN - MCQ - 3.2.19
Difficulty: Medium
Topic: Amplifying a noisy signal

Why does amplifying a noisy signal not improve its quality?

A. The noise is amplified along with the signal
B. Amplifiers change the frequency of the signal
C. Amplifiers add a delay to the signal
D. Amplifiers can work on digital signals alone

Answer: A

Explanation: An amplifier boosts everything it receives, so the noise grows by the same factor as the signal. The ratio of signal to noise stays unchanged.

### CN - MCQ - 3.2.20
Difficulty: Medium
Topic: Delay across a fibre link

Light travels through fibre at about 200,000 km per second. How long does a signal take to cross a 3,000 km fibre link?

A. 1.5 ms
B. 15 ms
C. 150 ms
D. 1.5 s

Answer: B

Explanation: Time = distance / speed = 3,000 ÷ 200,000 = 0.015 s, which is 15 ms.

### CN - MCQ - 3.2.21
Difficulty: Easy
Topic: Guarantee given by Manchester coding

Which feature does Manchester coding guarantee in every bit?

A. A change in the middle of the bit
B. A drop to zero volts after every bit
C. A flat level for the whole bit
D. A fixed positive voltage

Answer: A

Explanation: Manchester places a transition in the middle of every bit, with its direction carrying the data. The receiver can use these transitions to keep its clock aligned.

### CN - MCQ - 3.2.22
Difficulty: Hard
Topic: Average voltage of a line code

NRZ-L sends +1 V for a 1 and -1 V for a 0. A message is 80 per cent ones. What average voltage does the line carry, and what would Manchester give for the same message?

A. 0 V and +0.6 V
B. +0.6 V and +0.6 V
C. +0.8 V and 0 V
D. +0.6 V and 0 V

Answer: D

Explanation: NRZ-L averages 0.8 × (+1) + 0.2 × (-1) = +0.6 V, so the level drifts with the data. Manchester spends half of every bit high and half low, so it averages 0 V whatever the data.

### CN - MCQ - 3.2.23
Difficulty: Easy
Topic: Neighbouring network on same channel

A neighbour's wireless network on the same channel slows your link. Which impairment is this?

A. Attenuation
B. Thermal noise
C. Distortion
D. Interference

Answer: D

Explanation: Interference is unwanted energy from another transmitter. Because it has a source, moving to another channel or separating the devices can remove it.

### CN - MCQ - 3.2.24
Difficulty: Easy
Topic: Bits needed for 256 levels

A voice signal is quantised into 256 levels. How many bits does each sample need?

A. 4
B. 8
C. 16
D. 256

Answer: B

Explanation: Each sample is stored as a binary number, and 8 bits can represent 2^8 = 256 different values.

### CN - MCQ - 3.2.25
Difficulty: Easy
Topic: Restoring a digital signal

Over a very long cable, why is a digital signal easier to restore than an analog one?

A. Digital signals lose no strength on the way
B. Analog signals cannot be amplified at all
C. Digital signals travel faster than analog ones
D. A repeater can rebuild it exactly

Answer: D

Explanation: A digital signal takes only a few fixed values, so a repeater can decide which value was meant and send a clean new copy, discarding the noise. An analog signal can only be amplified, which magnifies the noise as well.

### CN - MCQ - 3.2.26
Difficulty: Medium
Topic: Effect of better signal quality

A channel's signal-to-noise ratio rises from 3 to 15 while its bandwidth stays the same. What happens to its capacity?

A. It doubles
B. It rises five-fold
C. It rises by about half
D. It stays the same

Answer: A

Explanation: Capacity is proportional to log2(1 + SNR). That is log2(4) = 2 before and log2(16) = 4 after, so the capacity doubles even though the signal-to-noise ratio rose five times.

### CN - MCQ - 3.2.27
Difficulty: Hard
Topic: Net gain of cable and amplifier

A 100 mW signal passes a cable that loses 10 dB, then an amplifier that gains 13 dB. Taking 3 dB as a factor of 2, about what power comes out?

A. 10 mW
B. 100 mW
C. 200 mW
D. 1,300 mW

Answer: C

Explanation: The net change is -10 + 13 = +3 dB, which doubles the power. So 100 mW becomes about 200 mW.

### CN - MCQ - 3.2.28
Difficulty: Medium
Topic: Lower order for a weak signal

Why does a radio use a lower-order modulation when the signal is weak?

A. Lower orders travel through walls at a higher speed
B. Lower orders use a wider channel
C. Higher orders need a thicker antenna
D. Closely spaced points blur in noise

Answer: D

Explanation: A higher-order scheme packs more points into the same space, so they sit closer together. When the signal is weak, noise can push a point onto its neighbour, so the radio picks a scheme with fewer, more widely spaced points.

### CN - MCQ - 3.2.29
Difficulty: Easy
Topic: Weakening along a cable

A signal gets weaker the farther it travels along a cable. What is this effect called?

A. Attenuation
B. Interference
C. Distortion
D. Crosstalk

Answer: A

Explanation: Attenuation is loss of signal power with distance, and every medium has it.

### CN - MCQ - 3.2.30
Difficulty: Medium
Topic: Bigger alphabet, same baud rate

At the same baud rate, a scheme is upgraded from 16 distinct symbols to 256. By what factor does the bit rate rise?

A. 2
B. 4
C. 8
D. 16

Answer: A

Explanation: Sixteen symbols carry 4 bits and 256 symbols carry 8 bits. The baud rate is unchanged, so the bit rate doubles.
