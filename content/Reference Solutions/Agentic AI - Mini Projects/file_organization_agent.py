"""Goal-Oriented File Organization Agent (standard library only, no model, no SDK).

The "agent" is a loop: decide an action, act, observe, update what it knows, repeat,
then verify the result in the real folder. A rule-based decide() stands in for the model.
"""
import os, shutil, tempfile

CATEGORY = {".txt": "Documents", ".docx": "Documents", ".pdf": "Documents", ".xlsx": "Documents",
            ".jpg": "Images", ".png": "Images"}
SAMPLE = ["notes.txt", "fees.pdf", "photo.jpg", "report.docx", "scan.PDF",
          "Budget.XLSX", "holiday.JPG", "logo.png", "mystery", "archive.zip"]


def make_sample(root):
    """A disposable folder. Documents/report.docx already exists, so moving report.docx will collide."""
    os.makedirs(os.path.join(root, "Documents"))
    open(os.path.join(root, "Documents", "report.docx"), "w").close()
    for name in SAMPLE:
        open(os.path.join(root, name), "w").close()


# ---- the three predefined actions: each returns an observation {"ok": bool, "msg": str, ...} ----
def categorize(root, name, dry):
    cat = CATEGORY.get(os.path.splitext(name)[1].lower())
    return {"ok": cat is not None, "category": cat, "msg": cat or "no rule for this file"}


def move(root, name, folder, dry):
    target = os.path.join(root, folder, name)
    if os.path.exists(target):
        return {"ok": False, "msg": "exists: " + folder + "/" + name}
    if not dry:
        os.makedirs(os.path.join(root, folder), exist_ok=True)
        shutil.move(os.path.join(root, name), target)
    return {"ok": True, "msg": ("would move to " if dry else "moved to ") + folder + "/"}


def rename(root, name, new, dry):
    if not dry:
        os.rename(os.path.join(root, name), os.path.join(root, new))
    return {"ok": True, "new": new, "msg": ("would rename to " if dry else "renamed to ") + new}


ACTIONS = {"categorize": categorize, "move": move, "rename": rename}


def decide(state):
    """Pick the next action from what the agent knows. A real agent would ask a model here."""
    for name, f in state.items():
        if f["stage"] == "new":
            return ("categorize", name)
        if f["stage"] == "known":
            return ("move", name, f["category"])
        if f["stage"] == "blocked":
            stem, ext = os.path.splitext(name)
            return ("rename", name, stem + "_1" + ext)
    return None                                           # nothing left to do: the goal check is next


def update(state, action, obs):
    """Observation handling: change what the agent believes about the file."""
    name = action[1]
    if action[0] == "categorize":
        state[name].update(stage="known" if obs["ok"] else "unknown", category=obs["category"])
    elif action[0] == "move":
        state[name]["stage"] = "done" if obs["ok"] else "blocked"
    elif action[0] == "rename":                           # the file now has a new name: track it under that name
        state[obs["new"]] = dict(state.pop(name), stage="known")


def verify(root, state, dry):
    """Check the goal in the world, not in the agent's story: every sortable file is in its folder."""
    if dry:
        return [n for n, f in state.items() if f["stage"] != "done" and f["stage"] != "unknown"]
    return [n for n, f in state.items() if f["stage"] == "done" and not os.path.exists(os.path.join(root, f["category"], n))]


def run(root, dry_run=False, max_steps=40):
    state = {n: {"stage": "new", "category": None} for n in sorted(os.listdir(root)) if os.path.isfile(os.path.join(root, n))}
    history, seen = [], {}
    for step in range(1, max_steps + 1):
        action = decide(state)
        if action is None:
            break
        seen[action] = seen.get(action, 0) + 1
        if seen[action] >= 3:                             # repetition guard
            return history, state, "stopped: " + str(action) + " repeated 3 times"
        obs = ACTIONS[action[0]](root, *action[1:], dry_run)
        history.append((step, action, obs["msg"]))
        update(state, action, obs)
    else:
        return history, state, "stopped: step limit of " + str(max_steps) + " reached"
    missing = verify(root, state, dry_run)
    if missing:
        return history, state, "goal NOT met: " + ", ".join(missing)
    left = sorted(n for n, f in state.items() if f["stage"] == "unknown")
    done = sum(1 for f in state.values() if f["stage"] == "done")
    return history, state, "goal met: %d files sorted, %d left for a person: %s" % (done, len(left), ", ".join(left))


def show(title, history, result):
    print(title)
    for step, action, msg in history:
        print("  step %2d  %-10s %-24s -> %s" % (step, action[0], " ".join(str(a) for a in action[1:]), msg))
    print("  result:", result, "\n")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as root:
        make_sample(root)
        h, s, r = run(root, dry_run=True)
        show("DRY RUN (nothing is moved)", h, r)
        print("  files still in the top folder:", len([n for n in os.listdir(root) if os.path.isfile(os.path.join(root, n))]), "\n")
        h, s, r = run(root)
        show("REAL RUN", h, r)
        for folder in sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))):
            print("  " + folder + "/", sorted(os.listdir(os.path.join(root, folder))))
        print("  top folder:", sorted(n for n in os.listdir(root) if os.path.isfile(os.path.join(root, n))), "\n")
    with tempfile.TemporaryDirectory() as root:
        make_sample(root)
        h, s, r = run(root, max_steps=8)
        show("A STEP LIMIT OF 8", h, r)
