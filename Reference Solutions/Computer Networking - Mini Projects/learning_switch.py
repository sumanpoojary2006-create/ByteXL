"""Reference solution, Unit 5 mini project: learning switch."""
PORTS = {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6}
FRAMES = [("A", "B"), ("B", "A"), ("C", "A"), ("A", "C"), ("D", "F"),
          ("F", "D"), ("B", "E"), ("E", "B"), ("C", "D"), ("D", "C")]

hub_unwanted = 0
for sender, receiver in FRAMES:
    hub_unwanted = hub_unwanted + (len(PORTS) - 2)       # every other host gets a copy

table = {}                                               # host -> port the switch learned
switch_unwanted = 0
for number, (sender, receiver) in enumerate(FRAMES, 1):
    table[sender] = PORTS[sender]                        # learn from the source
    if receiver in table:
        action = "forward to port " + str(table[receiver])
    else:
        action = "flood to " + str(len(PORTS) - 1) + " ports"
        switch_unwanted = switch_unwanted + (len(PORTS) - 2)
    print("frame", number, sender, "->", receiver, ":", action)
print("Table after 10 frames:", len(table), "hosts learned")
print("Unwanted copies | hub:", hub_unwanted, "| switch:", switch_unwanted)

# Host B is unplugged from port 2 and plugged into a new port 7.
print()
print("B moves to port 7 and nobody tells the switch")
sender_port = 7
for sender, receiver in [("A", "B"), ("B", "A"), ("A", "B")]:
    if sender == "B":
        table["B"] = sender_port
        print(sender, "->", receiver, ": table now says B is on port", table["B"])
    else:
        print(sender, "->", receiver, ": sent to port", table["B"],
              "(correct)" if table["B"] == sender_port else "(WRONG, B is on port 7)")
