## Introduction

A code review at a fintech company reaches a function called `encryptAadhaar`. The reviewer, Deepika, reads it twice and then walks over to the developer's desk.

The function takes the identity number, converts it to base64, and stores the result. The developer is entirely sincere: the value in the database is unreadable, he checked, it looks like a jumble of characters, and the field is called encrypted in the schema.

Deepika opens a terminal, pastes one stored value into a base64 decoder, and the identity number appears. It takes four seconds. There is no key involved anywhere, because base64 is not a secret-keeping mechanism at all; it is a way of writing binary data using printable characters, and its whole purpose is to be reversed by anybody who receives it.

The developer's mistake is worth taking seriously rather than laughing at, because it comes from a reasonable intuition: unreadable to me means protected. **Cryptography** is the discipline that replaces that intuition with a precise question, which is what an attacker must possess in order to reverse the transformation, and the answer must always be a key that they do not have.

**Definition:** `Cryptography` is the use of mathematical transformations to protect information. `Encryption` converts readable data into a form that can only be reversed with the correct key. `Encoding`, such as base64, changes representation without any key and provides no protection whatsoever.

![Deepika demonstrates that base64 encoding reverses without a key while encryption requires a protected key](images/01_intro_deepika_encoding_encryption.png)

## Four Tools, Four Different Guarantees

Nearly every mistake in this area comes from using one tool and expecting another's guarantee. There are four primitives, and each protects exactly one thing.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Primitive</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Guarantees</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Does not guarantee</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Symmetric encryption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidentiality</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">That the data was not tampered with, unless an authenticated mode is used</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Asymmetric encryption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidentiality without a shared secret</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Speed; it is far too slow for bulk data</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hashing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integrity detection</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidentiality, and it cannot be reversed by design</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Digital signature</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authenticity and non-repudiation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidentiality; a signed message is still readable</td>
    </tr>
  </tbody>
</table>

The third row is the one that catches people out most often, in both directions. Hashing a password is correct, because you never need the original back, only the ability to check a guess. Hashing a customer's phone number so it can be "recovered later" is not encryption and will not recover anything.

![Symmetric encryption, asymmetric encryption, hashing, and digital signatures are compared by their guarantees](images/01_concept_crypto_primitives.png)

## Symmetric Encryption

`Symmetric encryption` uses one key for both encrypting and decrypting. The standard is `AES`, with a key of 128 or 256 bits, and it is fast enough to encrypt everything you own without anyone noticing the cost.

Two details separate a correct use from a broken one.

**The mode matters.** AES is a way of encrypting a fixed-size block; a mode determines how a long message is handled. The mode to use is an authenticated one such as GCM, which produces a tag that detects any modification of the ciphertext. Without authentication, an attacker who cannot read your data may still be able to alter it in predictable ways, which is a confidentiality control silently failing to protect integrity.

**The initialisation vector must never repeat.** Encrypting two different messages with the same key and the same random starting value leaks information about the relationship between them. Correct libraries handle this for you, which is one of several reasons the strongest practical advice in this entire lesson is to use a well-reviewed library rather than assembling primitives yourself.

The problem symmetric encryption does not solve is distribution. If two parties need the same key, they must somehow agree on it without an eavesdropper learning it, and if a hundred parties must communicate privately in pairs, the number of keys grows uncomfortably. That is precisely the gap the next primitive fills.

## Asymmetric Encryption

`Asymmetric encryption`, also called public key cryptography, uses a mathematically linked pair: a `public key` that may be given to anyone, and a `private key` that never leaves its owner. What one encrypts, only the other can decrypt.

That single property produces two very different capabilities depending on which key is used first.

**Encrypt with the recipient's public key.** Only the recipient's private key can decrypt it. Anyone in the world can send you a confidential message with no prior arrangement, which is what solves the distribution problem.

**Encrypt, or more precisely sign, with your own private key.** Anyone with your public key can verify it came from you. This provides authenticity and non-repudiation rather than confidentiality, and it is the basis of digital signatures, certificates, and the identity provider assertions from the previous unit.

The common algorithms are RSA, which is older and requires large keys, and elliptic curve cryptography, which achieves comparable strength with far smaller keys and is now generally preferred for new systems.

Asymmetric encryption is slow, by a factor large enough to matter. Encrypting a video file with RSA is not a design choice anyone makes. Which leads directly to how these two are actually combined.

## The Hybrid Pattern, Which Is What Everything Really Does

Nearly every real system uses both primitives together, in a pattern worth recognising because you will meet it in TLS, in disk encryption, in messaging apps, and in cloud key services.

1. Generate a fresh random symmetric key, used for this message, this session, or this file only.
2. Encrypt the actual data with that symmetric key, quickly.
3. Encrypt the symmetric key itself with the recipient's public key, which is slow but the thing being encrypted is tiny.
4. Send both.

The recipient uses their private key to unwrap the symmetric key, then uses it to decrypt the data. You get the distribution advantage of asymmetric cryptography and the speed of symmetric cryptography, and the expensive operation is performed on a few hundred bits rather than a few gigabytes.

Hold on to this pattern. The key hierarchy in the cloud key management lessons later in this unit is the same idea, applied to storage rather than to messages.

## Hashing

A `hash function` takes input of any size and produces a fixed-size output, deterministically, in a way that cannot be reversed and where finding two inputs with the same output is computationally infeasible. The current standards are SHA-256 and SHA-3. MD5 and SHA-1 are broken for security purposes and should appear in your systems only in non-security contexts such as cache keys.

Hashing answers "has this changed" and "does this match", never "what was this". Its three common uses are worth separating.

**Integrity verification.** Publish the hash of a file; anyone can recompute it and detect modification. This is how software downloads are verified.

**Password storage**, as covered in the authentication lesson, using a deliberately slow function with a salt rather than a plain fast hash.

**Message authentication.** An `HMAC` combines a hash with a secret key, producing a value that only someone holding the key could have produced. This is how a webhook receiver verifies that a request genuinely came from the service it claims to come from, and it is the correct answer to a surprising number of "how do I know this call is legitimate" questions.

There is a common misuse worth naming. Hashing personal data such as a phone number or an identity number is often proposed as anonymisation. It is not, when the space of possible inputs is small: an attacker simply hashes all ten-digit numbers and matches. Hashing hides data only when the input is unpredictable, which is exactly why passwords need salts and why hashed identifiers need a secret key to be meaningfully protected.

## Randomness Is a Security Property

Every key, every initialisation vector, every session token, and every password reset link depends on the attacker being unable to predict a number.

Ordinary random number functions in most programming languages are designed for simulations and games. They are fast, they produce statistically reasonable sequences, and they are predictable from a small amount of observed output. Using one to generate a token means an attacker who sees a few tokens can compute the next ones.

Cryptographic random generators exist in every platform and are the only acceptable source: `secrets` in Python, `crypto.randomBytes` in Node, `SecureRandom` in Java. This is a small detail that fails silently and completely, which is what makes it worth a paragraph of its own.

## The Rule About Writing Your Own

The strongest practical guidance in cryptography is also the least glamorous: use well-reviewed implementations, at the highest level of abstraction available, and do not assemble primitives yourself.

The reason is not that the mathematics is beyond you. It is that secure implementation depends on details invisible in the algorithm: constant-time comparison so that the duration of a check does not leak the answer, correct padding, correct key derivation, correct handling of memory holding key material. Serious vulnerabilities in real products have come from a comparison that returned early on the first mismatched byte, not from a weakness in AES.

The practical version of this rule for a cloud engineer is a preference order:

1. Use the platform's managed encryption, where the provider handles algorithm, mode, and key handling.
2. Use a reputable high-level library that offers one obvious function for encrypting a message.
3. Use a low-level library with explicit modes only when you have a specific, argued reason.
4. Never implement a primitive.

Deepika's developer did not need to know AES modes. He needed to call the one function his platform already provided.

## What Encryption Does Not Do

Three limits are worth stating plainly, because encryption is often proposed as an answer to problems it cannot touch.

**It does not protect data in use.** Data being processed is decrypted in memory. An attacker with code execution on the machine reads it directly, whatever it looked like on disk. Confidential computing technologies address this and are not yet the default anywhere.

**It does not protect against an authorised user.** If the application can decrypt customer records, then an attacker who compromises the application can decrypt customer records. Encryption at rest is a defence against theft of storage, not against a compromised application, and this distinction is the entire subject of the encryption at rest lesson.

**It does not protect a key you have stored beside the data.** A database encrypted with a key sitting in a configuration file on the same server, in the same backup, offers protection against exactly one scenario, which is somebody stealing the disk and nothing else.

Every one of these limits points at the same place, which is where this unit is heading: the difficulty in cryptography is not the encryption, it is the key.

## Your Turn

Take three pieces of data that a college application would hold: a student's password, a student's phone number, and a student's uploaded fee receipt.

For each one, decide which primitive is correct, and write one sentence saying why the other three would be wrong. The password should take you thirty seconds. The phone number is the interesting one, because you need it back in readable form to send a message, which rules out hashing immediately.

Then answer the question the lesson has been building towards. For whichever items you decided to encrypt, write down where the key would live, who or what would be able to ask for decryption, and what an attacker would need to compromise in order to read the data.

If your answer to the last part is "the same server that holds the database", write down honestly which of the three threats from the final section your design actually stops. Most first designs stop exactly one, and recognising that before someone else does is the point of this exercise.
