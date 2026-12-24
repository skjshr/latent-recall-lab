"""Generate public, synthetic episodic recall fixtures. No model inference.
Run in Colab or any Python 3.10+ environment; only standard library.
The expected and evidence_ids fields belong to the evaluator, not the model.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

PEOPLE = ("Aki", "Haru", "Ren", "Sora", "Kai", "Mio", "Nao", "Rin")
PLACES = ("workshop", "studio", "library", "garden", "cafe", "station")
OBJECTS = ("mug", "notebook", "umbrella", "box", "bag", "key")
COLORS = ("red", "blue", "green", "black", "white", "yellow")


def episode(rng: random.Random, event_id: str, *, person=None, place=None, day=None):
    return {
        "id": event_id,
        "index": {
            "person": person or rng.choice(PEOPLE),
            "place": place or rng.choice(PLACES),
            "day": day if day is not None else rng.randint(1, 10),
            "minute": rng.randint(0, 1439),
        },
        "gist": {"object": rng.choice(OBJECTS), "action": rng.choice(("noticed", "moved", "received"))},
        "detail": {"color": rng.choice(COLORS), "serial": f"X{rng.randrange(1_000_000):06d}"},
    }


def make_case(rng: random.Random, number: int, mode: str):
    person, place = rng.choice(PEOPLE), rng.choice(PLACES)
    day = rng.randint(1, 10)
    ids = [f"{rng.getrandbits(64):016x}" for i in range(24)]
    memory = []
    # Mix same-day, same-person and same-place distractors. Only the intended
    # pair shares all three index values; no target-specific date range.
    for i, identifier in enumerate(ids):
        other = episode(rng, identifier, day=day if i % 3 == 0 else None,
                        person=person if i % 3 == 1 else None,
                        place=place if i % 3 == 2 else None)
        while (other["index"]["person"], other["index"]["place"], other["index"]["day"]) == (person, place, day):
            other = episode(rng, identifier, day=day if i % 3 == 0 else None,
                            person=person if i % 3 == 1 else None,
                            place=place if i % 3 == 2 else None)
        memory.append(other)
    a = episode(rng, ids[0], person=person, place=place, day=day)
    b = episode(rng, ids[1], person=person, place=place, day=day)
    t0 = rng.randint(0, 1410)
    a["index"]["minute"] = t0
    b["index"]["minute"] = t0 + rng.randint(1, 29)
    # Make the near distractor genuinely confusable.
    b["gist"]["object"] = a["gist"]["object"]
    b["detail"]["color"] = rng.choice([c for c in COLORS if c != a["detail"]["color"]])
    memory[0:2] = [a, b]
    # Keep IDs opaque and ordering randomized, independent of target placement.
    rng.shuffle(memory)
    at = f"{t0 // 60:02d}:{t0 % 60:02d}"
    cue = {"person": person, "place": place, "day": day, "minute": t0}
    if mode == "gist":
        question = f"What object did {person} encounter at the {place} on day {day} at {at}?"
        answer, evidence, field = a["gist"]["object"], [a["id"]], "gist.object"
    elif mode == "detail":
        question = f"What color was the object {person} encountered at the {place} on day {day} at {at}?"
        answer, evidence, field = a["detail"]["color"], [a["id"]], "detail.color"
    elif mode == "fine":
        question = f"What serial number did {person} observe at the {place} on day {day} at {at}?"
        answer, evidence, field = a["detail"]["serial"], [a["id"]], "detail.serial"
    elif mode == "missing":
        a["detail"]["color"] = None
        question = f"What color was the object {person} encountered at the {place} on day {day} at {at}?"
        answer, evidence, field = "UNKNOWN", [a["id"]], "detail.color"
    elif mode == "ambiguous":
        cue.pop("minute")
        question = (
            f"On day {day}, what color was the object {person} encountered at the {place}? "
            "If the evidence conflicts, say that it is ambiguous."
        )
        answer, evidence, field = "AMBIGUOUS", [a["id"], b["id"]], "detail.color"
    else:
        cue.pop("minute")
        question = f"At the {place} on day {day}, which color did {person} encounter first?"
        answer, evidence, field = a["detail"]["color"], [a["id"], b["id"]], "detail.color"
    return {
        "case_id": f"{number:05d}",
        "memory": memory,
        "question": question,
        "evaluation": {
            "mode": mode,
            "expected": answer,
            "evidence_ids": sorted(evidence),
            "structured_cue": cue,
            "field": field,
        },
    }


def generate(seed: int, count: int):
    rng = random.Random(seed)
    modes = ("gist", "detail", "fine", "missing", "ambiguous", "chronology")
    for i in range(count):
        yield make_case(rng, i, modes[i % len(modes)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--count", type=int, default=60)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if not 1 <= args.count <= 100_000:
        parser.error("count must be in 1..100000")
    # Do not inadvertently overwrite an existing dataset.
    with args.out.open("x", encoding="utf-8", newline="\n") as f:
        for case in generate(args.seed, args.count):
            f.write(json.dumps(case, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"Wrote {args.count} synthetic cases to {args.out}")


if __name__ == "__main__":
    main()
