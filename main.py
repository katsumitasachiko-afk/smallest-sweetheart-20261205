import json
import os
import re

words = lambda s: re.findall(r"[^\W_]+", s)
names = lambda s: [w for w in words(s) if w != "I" and w[0].isupper()]
moods = dict(happy="yay", sad="hug", tired="rest", anxious="calm",
             angry="vent", excited="hype", lonely="friend", bored="game")
src = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
for file in os.listdir(src):
    if not file.endswith(".in"):
        continue
    with open(os.path.join(src, file), encoding="utf-8") as f:
        case = json.load(f)
    message = case["message"]
    shared = {w.lower() for w in words(message) if len(w) >= 3}
    recall = []
    for line in case["history"]:
        if line.startswith("user: "):
            text = line[6:]
            if any(len(w) >= 3 and w.lower() in shared for w in words(text)):
                recall.extend(names(text))
    recall = list(dict.fromkeys(recall))
    reply = f'{case["name"]}, {moods[case["mood"]]}.'
    if recall:
        reply += " I remember " + " and ".join(recall) + "."
    previous = [line[11:] for line in case["history"]
                if line.startswith("companion: ")]
    if previous and [w.lower() for w in words(previous[-1])] == [
            w.lower() for w in words(reply)]:
        reply += " again."
    remember = ["met " + name for name in dict.fromkeys(names(message))]
    answer = {"reply": reply, "remember": remember}
    path = os.path.join(dst, file[:-3] + ".out")
    with open(path, "w", encoding="utf-8") as f:
        f.write(json.dumps(answer, ensure_ascii=True) + "\n")
    os.chmod(path, 0o644)
