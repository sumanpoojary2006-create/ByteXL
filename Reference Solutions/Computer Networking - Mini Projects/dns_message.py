"""Reference solution, Unit 12 mini project: DNS message builder and parser."""

def build_query(query_id, name):
    message = list(query_id.to_bytes(2, "big"))
    message = message + [0x01, 0x00]               # flags: a standard query, recursion wanted
    message = message + [0, 1, 0, 0, 0, 0, 0, 0]   # 1 question, 0 answers, 0 authority, 0 extra
    for label in name.split("."):
        message.append(len(label))                 # each label starts with its length
        message = message + list(label.encode())
    message.append(0)                              # the name ends with a zero byte
    message = message + [0, 1, 0, 1]               # type A, class IN
    return bytes(message)

def build_response(query, address, ttl):
    response = bytearray(query)
    response[2] = 0x81                             # flags: a response, recursion available
    response[3] = 0x80
    response[7] = 1                                # 1 answer
    response = response + bytes([0xC0, 0x0C])      # the name: "go back to byte 12"
    response = response + bytes([0, 1, 0, 1])      # type A, class IN
    response = response + ttl.to_bytes(4, "big")
    response = response + bytes([0, 4]) + bytes(address)
    return bytes(response)

def read_name(message, position):
    labels = []
    while True:
        length = message[position]
        if length == 0:
            return ".".join(labels), position + 1
        if length >= 0xC0:                         # a pointer to a name seen earlier
            target = (length - 0xC0) * 256 + message[position + 1]
            name, ignored = read_name(message, target)
            labels.append(name)
            return ".".join(labels), position + 2
        labels.append(message[position + 1:position + 1 + length].decode())
        position = position + 1 + length

def parse_response(message, expected_id):
    if int.from_bytes(message[0:2], "big") != expected_id:
        return "ignored: the id does not match our query"
    answers = int.from_bytes(message[6:8], "big")
    name, position = read_name(message, 12)
    position = position + 4                        # skip the question's type and class
    results = []
    for i in range(answers):
        owner, position = read_name(message, position)
        ttl = int.from_bytes(message[position + 4:position + 8], "big")
        length = int.from_bytes(message[position + 8:position + 10], "big")
        address = message[position + 10:position + 10 + length]
        results.append(owner + " -> " + ".".join(str(b) for b in address) + " (ttl " + str(ttl) + " s)")
        position = position + 10 + length
    return results

query = build_query(0x1A2B, "www.example.com")
print("Query (" + str(len(query)) + " bytes):", query.hex(" "))
response = build_response(query, [93, 184, 216, 34], 3600)
print("Response (" + str(len(response)) + " bytes):", response.hex(" "))
print("Parsed answer:", parse_response(response, 0x1A2B))
print("Wrong id     :", parse_response(response, 0x9999))
print("The answer's name takes 2 bytes instead of", len("www.example.com") + 2, "because of the pointer")
