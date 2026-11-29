"""Reference solution, Unit 15 mini project: message authentication."""
import hashlib
import hmac

KEY = b"shared-secret-demo-key"
seen_nonces = []

def sign(fields, key):
    text = "&".join(fields)
    return text, hmac.new(key, text.encode(), hashlib.sha256).hexdigest()

def verify(text, tag, key, now):
    expected = hmac.new(key, text.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(tag, expected):
        return "REJECT: tag does not match"
    parts = {}
    for piece in text.split("&"):
        name, value = piece.split("=")
        parts[name] = value
    if now - int(parts["time"]) > 30:
        return "REJECT: too old (" + str(now - int(parts["time"])) + " s)"
    if parts["nonce"] in seen_nonces:
        return "REJECT: nonce already used (replay)"
    seen_nonces.append(parts["nonce"])
    return "ACCEPT"

text, tag = sign(["amount=100", "to=41725", "nonce=a91", "time=1000"], KEY)
print("Signed message:", text)
print("Tag (first 16 hex digits):", tag[:16])
print("Genuine message          :", verify(text, tag, KEY, 1005))
print("Same message sent again  :", verify(text, tag, KEY, 1006))
print("Amount changed to 900    :", verify(text.replace("amount=100", "amount=900"), tag, KEY, 1007))
print("Signed with the wrong key:", verify(*sign(["amount=100", "to=41725", "nonce=b22", "time=1000"], b"guessed-key"), KEY, 1007))
print("Old message, fresh nonce :", verify(*sign(["amount=100", "to=41725", "nonce=c33", "time=1000"], KEY), KEY, 1100))
print("Fresh, correct message   :", verify(*sign(["amount=100", "to=41725", "nonce=d44", "time=1100"], KEY), KEY, 1101))

different = 0
other = sign(["amount=900", "to=41725", "nonce=a91", "time=1000"], KEY)[1]
for i in range(64):
    if tag[i] != other[i]:
        different = different + 1
print("One character changed in the message ->", different, "of 64 tag digits changed")
