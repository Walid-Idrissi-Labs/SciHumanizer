#!/usr/bin/env python3
"""Blind read: does a fresh reader pick the draft out from real human prose?

The analyzer counts what can be counted. What readers go by is mostly not countable: which moves
the text makes, what it explains that needed no explaining, how it ends (research-digest section
10). A model asked whether its own text "sounds human" cannot tell (it prefers model text), but a
fresh reader given the draft among real human excerpts of the same register does separate them:
in the benchmark behind this script such a reader ranked nearly every model text above every human one.
So the check is comparative and blind, never a self-assessment.

  blind_read.py exemplars --register scientific --lang en [--n 3] [--seed 1]
        print human excerpts of that register: read them before drafting
  blind_read.py pack DRAFT --register scientific [--lang en] [--n 5] [--seed 1]
        write DRAFT.blind.txt (the draft in excerpts, mixed with human excerpts) and DRAFT.blind.key.json,
        and print the prompt for a FRESH subagent that has seen neither the draft nor this skill
  blind_read.py score DRAFT [REPLY.json]
        read the subagent's reply (default DRAFT.blind.reply.json); print the verdict and the cues

Verdict  READS AS HUMAN   the draft's mean score is under 50 and within 10 points of the human
                          excerpt the reader trusted least
         PICKED OUT       otherwise: revise the quoted sentences (SKILL.md, Phase 6), then pack
                          again with another --seed and a new subagent
The reader is a model too, and a single read is noisy (about +/-10 points between reads): the
verdict is evidence about how the prose reads, not proof of anything, and no statement about
detectors. The human excerpts are listed with their licences in NOTICE.md.
"""
import argparse
import json
import os
import random
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import textcore as T  # noqa: E402

EXEMPLARS = os.path.join(T.DATA, "exemplars.json")
CHUNK = 230          # words per excerpt of the draft: the size of the human excerpts
MARGIN = 10          # points above the least trusted human excerpt that still count as "not picked out"

PROMPT = """You are an experienced editor who reads a great deal of prose, both written by people and written by large language models. The file {batch} contains several excerpts, separated by lines like "=== T01 ===". Each one is either (a) taken from a text published by a human author before 2020, or (b) written by a current large language model. The mix is unknown: any number of them may be model-written, and several excerpts may come from one document. Citation markers were removed from all of them and their typography was normalised, so ignore missing citations, spacing and formatting, and judge the writing itself.

For each excerpt, estimate the probability (0 to 100) that a language model wrote it, and give the cues that drove your estimate, most decisive first (up to 5), quoting the exact words of the excerpt for each. A cue may point either way.

Read only that one file. Use no other tools except to write your answer. Write the answer as JSON to {reply} in this form:
[{{"id": "T01", "p_ai": 85, "cues": [{{"dir": "ai", "quote": "...", "why": "..."}}, {{"dir": "human", "quote": "...", "why": "..."}}]}}]
Make sure the file is valid JSON (escape double quotes inside strings). Reply with just: done"""


def clean(text):
    """What the reader sees: no headings, no emphasis marks, no citation markers, plain typography."""
    text = re.sub(r"^#+ .*$", "", text, flags=re.M)
    text = re.sub(r"\*\*(.+?)\*\*|__(.+?)__", lambda m: m.group(1) or m.group(2), text)
    text = T.strip_citations(text)
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), (" ", " "), (" ", " ")):
        text = text.replace(a, b)
    text = re.sub(r"[ \t]+([,.;)])", r"\1", re.sub(r"\(\s*\)", "", text))
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def load_exemplars(register, lang):
    with open(EXEMPLARS, encoding="utf-8") as fh:
        rows = [r for r in json.load(fh) if r["lang"] == lang]
    same = [r for r in rows if r["register"] == register]
    return same or [r for r in rows if r["register"] != "abstract"]


def chunks(text):
    """The draft in consecutive excerpts of about CHUNK words, cut at paragraph ends where possible."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    out, cur, n = [], [], 0
    for p in paras:
        w = len(p.split())
        if cur and n + w > CHUNK * 1.4:
            out.append("\n\n".join(cur))
            cur, n = [], 0
        cur.append(p)
        n += w
    if cur:
        if out and n < CHUNK * 0.5:
            out[-1] += "\n\n" + "\n\n".join(cur)
        else:
            out.append("\n\n".join(cur))
    return out


def cmd_exemplars(a):
    rows = load_exemplars(a.register, a.lang)
    random.Random(a.seed).shuffle(rows)
    for r in rows[:a.n]:
        print("--- %s, %s (%s). %s. %s\n%s\n" % (r["authors"], r["year"], r["source"], r["kind"], r["licence"], r["text"]))
    return 0


def cmd_pack(a):
    draft = clean(T.read_text(a.draft))
    lang = a.lang or T.detect_lang(draft)
    rng = random.Random(a.seed)
    mine = chunks(draft)
    humans = load_exemplars(a.register, lang)
    rng.shuffle(humans)
    humans = humans[:max(a.n, len(mine) + 2)]
    rows = [("draft", "part %d" % (i + 1), t) for i, t in enumerate(mine)] + [("human", h["id"], clean(h["text"])) for h in humans]
    rng.shuffle(rows)
    base = os.path.splitext(a.draft)[0]
    key = {"T%02d" % k: [src, ref] for k, (src, ref, _) in enumerate(rows, 1)}
    with open(base + ".blind.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join("=== T%02d ===\n%s\n" % (k, t) for k, (_, _, t) in enumerate(rows, 1)))
    with open(base + ".blind.key.json", "w", encoding="utf-8") as fh:
        json.dump(key, fh)
    print("%d excerpts of the draft and %d human excerpts (%s, %s) -> %s.blind.txt" % (len(mine), len(humans), a.register, lang, base))
    print("Give this prompt, and nothing else, to a fresh subagent (the strongest model available):\n")
    print(PROMPT.format(batch=os.path.abspath(base + ".blind.txt"), reply=os.path.abspath(base + ".blind.reply.json")))
    return 0


def verdict(draft_scores, human_scores):
    d = statistics.mean(draft_scores)
    return d < 50 and d <= max(human_scores) + MARGIN


def cmd_score(a):
    base = os.path.splitext(a.draft)[0]
    with open(base + ".blind.key.json", encoding="utf-8") as fh:
        key = json.load(fh)
    with open(a.reply or base + ".blind.reply.json", encoding="utf-8") as fh:
        reply = {r["id"]: r for r in json.load(fh)}
    missing = sorted(set(key) - set(reply))
    if missing:
        print("the reply has no entry for %s: ask the reader again" % ", ".join(missing))
        return 2
    d = [(ref, float(reply[t]["p_ai"]), reply[t].get("cues") or []) for t, (src, ref) in sorted(key.items()) if src == "draft"]
    h = [float(reply[t]["p_ai"]) for t, (src, _) in key.items() if src == "human"]
    ok = verdict([p for _, p, _ in d], h)
    print("Blind read: draft %.0f (%s); human excerpts %s, mean %.0f  ->  %s" % (
        statistics.mean(p for _, p, _ in d), ", ".join("%s %.0f" % (ref, p) for ref, p, _ in d),
        "%.0f-%.0f" % (min(h), max(h)), statistics.mean(h), "READS AS HUMAN" if ok else "PICKED OUT"))
    print("(probability, 0-100, that a model wrote it, as estimated by one fresh reader; a single read varies by about 10 points)")
    for ref, p, cues in d:
        for c in cues:
            if c.get("dir") != "human":
                print("  %s: \"%s\"  <- %s" % (ref, (c.get("quote") or "").strip(), (c.get("why") or "").strip()))
    kept = [c for _, _, cues in d for c in cues if c.get("dir") == "human"]
    if kept:
        print("read as human (keep): " + "; ".join("\"%s\"" % (c.get("quote") or "").strip()[:80] for c in kept[:6]))
    return 0 if ok else 1


def selftest():
    assert chunks("a " * 100 + "\n\n" + "b " * 250 + "\n\n" + "c " * 60) == [("a " * 100).strip(), ("b " * 250).strip() + "\n\n" + ("c " * 60).strip()]
    assert "(" not in clean("Shown before (Smith et al., 2019) and **again** [12].") and "again" in clean("**again**")
    assert verdict([30, 40], [5, 28]) and not verdict([30, 60], [5, 28]) and not verdict([55], [70])
    langs = {(r["lang"], r["register"]) for r in json.load(open(EXEMPLARS, encoding="utf-8"))}
    assert {("en", "scientific"), ("en", "general"), ("fr", "scientific"), ("fr", "general")} <= langs, langs
    print("blind_read selftest: all checks passed")
    return 0


def main(argv=None):
    T.utf8_output()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("exemplars")
    k = sub.add_parser("pack")
    k.add_argument("draft")
    for q in (e, k):
        q.add_argument("--register", default="scientific", choices=["scientific", "abstract", "general"])
        q.add_argument("--lang", choices=["en", "fr"], default=None)
        q.add_argument("--seed", type=int, default=1)
    e.add_argument("--n", type=int, default=3)
    e.set_defaults(lang="en")
    k.add_argument("--n", type=int, default=5, help="human excerpts in the batch (at least two more than the draft has)")
    s = sub.add_parser("score")
    s.add_argument("draft")
    s.add_argument("reply", nargs="?")
    sub.add_parser("selftest")
    a = p.parse_args(argv)
    return {"exemplars": cmd_exemplars, "pack": cmd_pack, "score": cmd_score, "selftest": lambda _: selftest()}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
