"""Reference solution, Unit 4 mini project: frame builder and error detector."""
import random

FLAG = 0x7E
ESCAPE = 0x7D

def crc8(data):
    value = 0
    for byte in data:
        value = value ^ byte
        for bit in range(8):
            if value & 0x80:
                value = ((value << 1) ^ 0x07) & 0xFF      # polynomial x^8 + x^2 + x + 1
            else:
                value = (value << 1) & 0xFF
    return value

def stuff(data):
    out = []
    for b in data:
        if b == FLAG or b == ESCAPE:
            out.append(ESCAPE)
            out.append(b ^ 0x20)
        else:
            out.append(b)
    return out

def unstuff(data):
    out = []
    i = 0
    while i < len(data):
        if data[i] == ESCAPE:
            out.append(data[i + 1] ^ 0x20)
            i = i + 2
        else:
            out.append(data[i])
            i = i + 1
    return out

def build_frame(payload):
    body = list(payload) + [crc8(payload)]
    return [FLAG] + stuff(body) + [FLAG]

def check_frame(frame):
    body = unstuff(frame[1:-1])
    payload = body[:-1]
    return crc8(payload) == body[-1], bytes(payload)

def parity_ok(payload, parity):
    ones = 0
    for b in payload:
        ones = ones + bin(b).count("1")
    return ones % 2 == parity

payload = b"PAY 1200 TO 7788~}"
frame = build_frame(payload)
print("Payload:", payload)
print("Frame on the wire:", bytes(frame).hex(" "))
ok, back = check_frame(frame)
print("Receiver check:", ok, "| payload recovered:", back == payload)
print("Flag bytes inside the frame body:", frame[1:-1].count(FLAG))

rng = random.Random(4)                     # fixed seed: the same damage on every run
parity = bin(int.from_bytes(payload, "big")).count("1") % 2
bits = len(payload) * 8
for name, flips in [("1 bit flipped", 1), ("2 bits flipped", 2), ("burst of 8 bits", 8)]:
    parity_caught = 0
    crc_caught = 0
    for trial in range(2000):
        number = int.from_bytes(payload, "big")
        if flips == 8:
            start = rng.randrange(bits - 7)
            number = number ^ (255 << start)
        else:
            for position in rng.sample(range(bits), flips):
                number = number ^ (1 << position)
        damaged = number.to_bytes(len(payload), "big")
        if not parity_ok(damaged, parity):
            parity_caught = parity_caught + 1
        if crc8(damaged) != crc8(payload):
            crc_caught = crc_caught + 1
    print(name, "| parity caught", parity_caught, "of 2000 | CRC-8 caught", crc_caught, "of 2000")
